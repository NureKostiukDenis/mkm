---
tags:
Related:
  - "[[Apparatus]]"
  - "[[12_ЧЕРНЕТКА ВСТУПУ UA EN]]"
  - "[[Strategy]]"
  - "[[Problem Statment]]"
Date: 2026-12-15
---

# Research Proposal Apparatus (English Translation)

**Title:** A Method for Class-Aware In-JVM Isolation and Adaptive Concurrency Control at the Native Boundary (`JNI`/`Panama FFM`) of Virtual Threads.

---

## 1. Problem Statement

In server-side JVM systems (`JDK 21–25`) that execute fast socket I/O requests alongside blocking native calls (`JNI`/`Panama FFM`) on **Virtual Threads**, high concurrency leads to increased **Per-Class P99 Tail Latency** (`P99`), **JVM Heap Memory (`Heap`)**, and **Maximum Resident Set Size (`Max RSS`)** (`A108`, `A66`). Contention over shared resources degrades **Goodput** (`A53`, `A93`, `A17`), while globally aggregated `P95`/`P99` metrics induce **Composition Masking**, hiding latency degradation in an individual request class (`A82`). Existing approaches do not address this setting: predictive thread-pool controllers target classical `ThreadPoolExecutor` on `OpenJDK 17` without testing extreme load shifts, where point-prediction models incur 23.76% **Service Level Objective (`SLO`)** violations compared to 2.48% with a **Conformal Prediction Margin** (`A35`), and linear models remain restricted to batch workloads (`A24`); in-process isolation without task cancellation retains only 53.9% throughput compared to 96% for targeted cancellation that requires manual annotation of cancellation points (`A80`, `A53`); client-side adaptive timeouts exhibit rate volatility under gradual overload and require server-side **Backpressure** (`A17`), while event-driven `AIMD` has been evaluated only in network-node simulations (`A26`).

This problem is becoming more acute over the lifecycle horizon of the `JDK 21–25` LTS releases (based on `2022–2026` evidence):
- **Trend:** Adoption of M:N **Virtual Threads** (`JDK 21–25`, where `JEP 491` eliminated **Carrier Pinning** for `synchronized` blocks but not at the **Native Boundary (`JNI`/`Panama FFM`)** and *upcalls*, `A66`, `A52`, `A108`), alongside shifts toward in-process isolation and server-side load shedding (`A80`, `A53`, `A17`, `A93`), hybrid adaptive controllers with formal safety guards (`A26`, `A35`, `A27`, `D02`), and per-class observability (`A82`, `A08`).
- **Drivers:** Demand for scaling I/O-intensive JVM services without reactive frameworks (`A66`), mismatch between `ThreadLocal` buffer assumptions and native marshaling overheads (`A52`, `A66`), high `SLO` violation rates of point ML predictors (`23.76%` in `A35`), and the insensitivity of global percentiles to minority or lightweight class degradation (`A82`).
- **Amplifying Condition and Horizon:** When fast I/O operations and blocking native calls (`JNI`/`Panama FFM`, *upcalls*) coexist under **Load Bursts** without class-aware isolation and adaptive **Backpressure**, cascading `P99` degradation and `Heap`/`Max RSS`/`NMT committed` growth intensify across the `JDK 21–25` LTS lifecycle (`A82` explicitly notes class-aware control as an open research direction).

---

## 2. Research Objective

To reduce **Per-Class P99 Tail Latency** of fast socket I/O requests under native-call **Load Bursts** (`JNI`/`Panama FFM`) within a standard JVM process (`OpenJDK 25 + G1GC`) by at least **15%**—and reduce `P99` `SLO` violation rates by at least **50%**—compared to a **Static Semaphore Bulkhead**, while maintaining the **Native-Class Rejection Ratio** within $V_L / V_{zah} \le 0.85$ (where $V_L$ is the number of native-class rejections and $V_{zah}$ is the total number of rejections over observation interval $t$, following `D02` *[CLARIFY IN ORIGINAL #5]*); to preserve steady-state **Goodput** ($\ge +15\%$ over a conservative **Static Semaphore Bulkhead**, $\ge 90\%$ of default `ForkJoinPool`, with median latency `P50` increase $\le +5\%$); and to reduce peak **Maximum Resident Set Size (`Max RSS`)** and **Committed Native Memory (`NMT committed`)** by at least **25%** compared to a minimally expanded **Carrier Threads** pool (and peak **JVM Heap Memory (`Heap`)** by at least **15%** compared to an unisolated `ForkJoinPool`), by designing a class-aware isolation method and a lightweight Java wrapper library with adaptive concurrency control.

---

## 3. Research Questions

- **RQ1 (Descriptive / Causal):** How do **Per-Class P99 Tail Latency** ($P_{95}$, $P_{99}$) of fast socket I/O requests and memory consumption (`Heap`, `Max RSS`, `NMT`) behave in JVM **Virtual Threads** (`JDK 21` vs. `JDK 25`) under **Load Bursts** of native calls (`JNI`, `Panama FFM`, *upcalls*), and what share of this degradation is attributable specifically to **Carrier Pinning** compared to contention outside the carrier pool (CPU saturation, GC/safepoint pauses, OS-level blocking) and observability lag? *[CLARIFY IN ORIGINAL #1]*
- **RQ2 (Constructive):** How can a class-aware isolation method and a lightweight adaptive concurrency controller with per-class feedback (based on event-driven `AIMD` / **Conformal Prediction Margin**, early **Backpressure**, and **Lock-Free Coordination**) be designed within a single standard JVM process (without modifying the runtime or OS) to bound native calls during **Load Bursts** without oscillations, steady-state traffic degradation, or complete starvation of the native class? *[CLARIFY IN ORIGINAL #3]*
- **RQ3 (Evaluative / Comparative):** To what extent do the proposed method and Java wrapper library outperform baseline strategies (default `ForkJoinPool`, **Static Semaphore Bulkhead**, dedicated `FixedThreadPool`, and expanded **Carrier Threads** pool) along the multidimensional trade-off *(**Per-Class P99 Tail Latency** of fast I/O vs. **Goodput** vs. `Heap`/`Max RSS`/`NMT`)*, and under what workload parameter boundaries (native blocking duration, native request share, burst pattern, `G1GC` vs. `ZGC`, `JDK 21` vs. `JDK 25`) is this advantage preserved or negated? *[CLARIFY IN ORIGINAL #2]*

---

## 4. Hypotheses

> **Common Evaluation Conditions (`H1`–`H3`):** Primary configuration is **OpenJDK 25 LTS + G1GC** on a bare-metal host (`Intel Core i5-10400F`, `cgroups`/`taskset` 4+2 physical cores with SMT disabled, fixed `-Xms/-Xmx`, 15–30 independent runs with JVM restarts) executing a synthetic two-class workload (fast socket I/O requests + real C/C++ blocking calls and *upcalls* via `JNI` and `Panama FFM`). `OpenJDK 21 LTS` and `ZGC` are evaluated via **One-Factor-at-a-Time Sensitivity Analysis (`OFAT`)**; dedicated `FixedThreadPool` is evaluated within the comparative **Pareto Frontier** analysis (`RQ3`).

- **H1 (Tail-Latency Protection Under Load Bursts):** Under short **Load Bursts** of mixed traffic on the primary configuration (`OpenJDK 25 + G1GC`, `JNI`/`Panama FFM`), applying the Java wrapper library with class-aware adaptive concurrency control **reduces** **Per-Class P99 Tail Latency** of fast I/O requests by **at least 15%** and `P99` `SLO` violation rates by **at least 50%** compared to a **Static Semaphore Bulkhead** (calibrated as the *minimum limit achieving ≥ 95% of steady-state Goodput*), while satisfying the safety bound $V_L / V_{zah} \le 0.85$ (preventing complete starvation of the native class).
  - **H0 (`H1`):** Under the same conditions, the reduction in fast-I/O **Per-Class P99 Tail Latency** is less than **15%**, **or** the reduction in `P99` `SLO` violations is less than **50%**, **or** $V_L / V_{zah} > 0.85$.
- **H2 (Steady-State Goodput and Median Latency Preservation):** Under steady-state (non-burst) mixed traffic on the primary configuration (`OpenJDK 25 + G1GC`, `JNI`/`Panama FFM`), applying the Java wrapper library **increases** **Goodput** by **at least 15%** compared to a conservative **Static Semaphore Bulkhead** (calibrated as the *maximum limit that still keeps fast-I/O `P99` within `SLO` under the `H1` burst*), while retaining **≥ 90%** of default `ForkJoinPool` **Goodput** with a median latency (`P50`) increase of **at most 5%**.
  - **H0 (`H2`):** Under the same conditions, the **Goodput** gain over the conservative **Static Semaphore Bulkhead** is less than **15%**, **or** **Goodput** drops below **90%** of default `ForkJoinPool`, **or** `P50` increases by **more than 5%**.
- **H3 (Memory Bounding Under Load Bursts):** Under short **Load Bursts** of native calls (`JNI`/`Panama FFM`) on the primary configuration (`OpenJDK 25 + G1GC`), applying the Java wrapper library **reduces** peak **Maximum Resident Set Size (`Max RSS`)** **and** **Committed Native Memory (`NMT committed`)** by **at least 25%** compared to static expansion of the **Carrier Threads** pool (calibrated as the *minimum `maxPoolSize` keeping fast-I/O `P99` within `SLO` under the `H1` burst*), and **reduces** peak **JVM Heap Memory (`Heap`)** by **at least 15%** compared to unisolated `ForkJoinPool` (where carrier blocking triggers queue buildup of Virtual Threads), provided fast-I/O **Per-Class P99 Tail Latency** degrades by **at most +5%** relative to the expanded carrier pool and remains within `SLO`.
  - **H0 (`H3`):** Under the same conditions, the reduction in `Max RSS` **or** `NMT committed` is less than **25%** relative to the minimally expanded carrier pool, **or** the reduction in peak `Heap` is less than **15%** relative to unisolated `ForkJoinPool`, **or** fast-I/O `P99` degrades by **more than +5%** (or violates `SLO`).

---

## 5. Research Method

The study follows **Design Science Research Methodology (`DSRM`, Peffers et al., 2007)** combined with **controlled laboratory experimentation and benchmarking (ACM SIGSOFT standards)** across four sequential work packages:

1. **Diagnostic Bare-Metal Benchmarking (`RQ1`, `DSRM 1–2`):** Measure per-class `P95`/`P99`, **Goodput**, `Heap`, `Max RSS`, and `NMT` under `JNI`/`Panama FFM` and *upcall* **Load Bursts**, and attribute the dominant degradation factor (**Carrier Pinning** vs. CPU/GC/`futex`/detection lag) using hardware isolation (`cgroups`/`taskset` 4+2 physical cores, SMT disabled), per-class `HdrHistogram`, `JFR`, `NMT`, and `eBPF` (`A08`, `A31`, `A43`, `A82`). *Output:* per-class diagnostic and attribution methodology, empirical bottleneck map, and quantitative controller requirements.
2. **Class-Aware Method Design (`RQ2` — Method, `DSRM 2–3`):** Formally specify the in-JVM class-aware isolation and adaptive concurrency control method (`JDK 21–25`, without JVM/OS modifications or manual cancellation-point annotations) grounded in kernel theories: event-driven `AIMD` (`A26`), $M/M/1$ queueing model (`A27`), **Conformal Prediction Margin** and oscillation damping (`A35`), per-class monitoring (`A82`), and rejection balance $V_L / V_{zah} \le 0.85$ (`D02`). *Output:* formal method specification.
3. **Lightweight Wrapper Instantiation and Verification (`RQ2` — Instantiation, `DSRM 3–4`):** Implement the method as a lightweight Java wrapper library (`JDK 21–25`) using **Lock-Free Coordination** (`D03`), verify **Conformal Prediction Margin** behavior and limit stabilization via unit/stress tests, benchmark critical-path overhead with `JMH`, and run pilot burst demonstrations on the bare-metal testbed. *Output:* verified Java wrapper library with bounded overhead and stabilized concurrency limits.
4. **Controlled Comparative Evaluation, `OFAT` Sensitivity, `ABC` Validity Analysis, and Reproducibility Package (`RQ3`, `H1`–`H3`, `DSRM 5–6`):** Evaluate the library against 4 calibrated baselines (default `ForkJoinPool`, **Static Semaphore Bulkhead**, dedicated `FixedThreadPool`, minimally expanded **Carrier Threads** pool) on `OpenJDK 25 + G1GC` (+ `OFAT` for `JDK 21` and `ZGC`) using randomized runs, JIT warm-up control (`A43`), 15–30 independent runs, nonparametric **Mann–Whitney / Wilcoxon** and **Kruskal–Wallis** tests, bootstrap confidence intervals, Vargha–Delaney effect size $\hat{A}_{12}$, **Pareto Frontier** dominance, and validity assessment under the **ABC Framework (Stol & Fitzgerald)**. *Output:* three-dimensional Pareto evaluation methodology and results, `H1`–`H3` verdicts, effectiveness boundary map, documented `ABC` limitations, and an open reproducibility package (code, testbed, raw logs, analysis scripts).

---

## 6. Expected Contributions

### Scientific Contributions
1. **Novel Method (*First Proposed*):** A class-aware in-JVM isolation and adaptive concurrency control method at the **Native Boundary (`JNI`/`Panama FFM`)** of **Virtual Threads** that counteracts **Composition Masking** *(from Work Package 2; verified via `H1`)*.
2. **Improved Mechanism (*Improved*):** An adaptive concurrency-limiting mechanism integrating a **Conformal Prediction Margin**, limit stabilization, and **Lock-Free Coordination** *(from Work Packages 2 and 3; verified via `H2`, `H3`)*.
3. **Extended Evaluation Methodology (*Further Developed*):** A methodology for per-class diagnosis and dominant-factor attribution of **Virtual Threads** degradation at the **Native Boundary (`JNI`/`Panama FFM`)**, combined with three-dimensional **Pareto Frontier** evaluation against 4 calibrated baselines under JVM non-stationarity control *(from Work Packages 1 and 4; verified via `RQ1` and `RQ3`)*.

### Practical Impact
- **For High-Load JVM Service Architects and SRE/DevOps Operators (`JDK 21–25`):** A lightweight Java wrapper library and effectiveness boundary map for protecting fast-I/O **Per-Class P99 Tail Latency** and bounding `Heap`, `Max RSS`, and `NMT committed` without JVM/OS modifications.
- **For Server-Side JVM Framework Developers:** A reproducible bare-metal testbed and diagnostic methodology for evaluating the **Native Boundary (`JNI`/`Panama FFM`)** against **Composition Masking**.

---

## 7. Scope and Limitations

- **Research Scope:** Execution of mixed concurrent workloads (fast socket I/O requests and blocking `JNI`/`Panama FFM` native calls) on **Virtual Threads** in server-side JVM systems (`JDK 21–25`) under steady-state and **Load Burst** regimes, focusing specifically on class-aware in-JVM isolation and lightweight adaptive concurrency control at the native boundary.
- **Methodological Trade-Off (`ABC Framework`, Stol & Fitzgerald):** The laboratory strategy deliberately prioritizes **Precision** (internal validity via bare-metal Linux isolation, `cgroups`/`taskset` 4+2 physical cores, SMT disabled, 15–30 independent runs) while explicitly trading off **Realism** (synthetic two-class workloads without live production traffic or container orchestration) and **Generalizability** (single 6-core non-NUMA `x86_64` host, `OpenJDK 25 + G1GC` primary configuration with `OFAT` sensitivity for `OpenJDK 21` and `ZGC`) *[CLARIFY IN ORIGINAL #4]*.

---

## Категорії українського апарату без прямого відповідника в англомовній традиції SE

| Українська категорія | Чому немає прямого відповідника в SE-статтях / proposals | Як передано в англійському тексті |
| --- | --- | --- |
| **Об’єкт і предмет дослідження** | В англомовній традиції програмної інженерії пару *object vs. subject* не виділяють окремим формальним блоком (термін *subject* у SE зазвичай означає *human participants* або *subject systems*). | Інтегровано в **`Scope and Limitations` (`Research Scope`)** як межі досліджуваної системи й фокус аналізу без буквального *object/subject*. |
| **Рівні наукової новизни** (*«вперше запропоновано» / «удосконалено» / «набуло подальшого розвитку»*) | Формальна трирівнева градація новизни є специфікою української атестаційної традиції (ВАК/МОН), а не міжнародних конференцій (`ICSE`/`FSE`/`ASPLOS`). | Передано в **`Expected Contributions` (`Scientific Contributions`)** як *Novel Method (First Proposed)*, *Improved Mechanism (Improved)* та *Extended Evaluation Methodology (Further Developed)* із явним збереженням рівня в дужках. |
| **Актуальність (із 3-складовим прогнозом)** | Замість окремого розділу «Актуальність» англомовні статті поєднують мотивацію, прогалину та тренди у **`Problem Statement`**. | Об’єднано з постановкою проблеми у **`1. Problem Statement`** зі збереженням усіх 3 складових прогнозу (*Trend*, *Drivers*, *Amplifying Condition and Horizon*). |
| **Завдання дослідження** | В англомовних *research proposals* перелік «Завдань» не дублюють окремо від методології — їх подають як етапи / *work packages* усередині **`Research Method`**. | Інтегровано в **`5. Research Method`** як 4 послідовні *work packages* (`DSRM 1–6`), кожен із прив’язкою до `RQ`, методу й виходу. |
| **Практичне значення** | Зазвичай не виноситься окремим розділом на рівні методологічного апарату, а об’єднується з науковим внеском. | Передано підрозділом **`Practical Impact`** усередині **`6. Expected Contributions`** зі збереженням обох груп стейкхолдерів. |

---

## Місця, де переклад змушує уточнити оригінал (`[CLARIFY IN ORIGINAL]`)

1. **`[CLARIFY IN ORIGINAL #1]` — `RQ1` (`Apparatus.md`):** фраза *«яка частка цієї деградації зумовлена саме закріпленням потоків-носіїв... та лагом спостережуваності»* при перекладі англійською (*«what share of this degradation... and observability lag»*) оголює дві неточності оригіналу: (а) хвостові перцентилі `P99` неадитивні, тому точніше «домінантний чинник / відносний внесок» (як уже записано у Завданні 1); (б) *«лаг спостережуваності»* не визначений у Глосарії й не узгоджений із «затримкою детекції спайку» у Завданні 1; також у `RQ1` випав `Goodput`, який є у Завданні 1.
2. **`[CLARIFY IN ORIGINAL #2]` — `RQ3` (`Apparatus.md`):** формулювання *«Наскільки ... перевершують ... ця перевага»* (*«To what extent do ... outperform ... this advantage»*) в англомовній рецензентській культурі виглядає як навідне питання (*leading question*); у Завданні 4 вже вжито нейтральне *«карта меж виграшу/деградації»* — варто вирівняти `RQ3` в оригіналі.
3. **`[CLARIFY IN ORIGINAL #3]` — `RQ2` (`Apparatus.md`):** скісна риска у *«на базі подієвого AIMD / конформного запасу»* створює двозначність (*AIMD або конформний запас* vs *поєднання AIMD і конформного запасу*), тоді як Завдання 2 та Новизна 2 поєднують обидва механізми разом.
4. **`[CLARIFY IN ORIGINAL #4]` — `Scope and Limitations` (`Apparatus.md`):** у самому `Apparatus.md` обмеження за рамкою `ABC` (*Precision* vs *Realism*/*Generalizability*) згадано лише побіжно в описі Завдання 4, без окремого підрозділу обмежень із конкретними межами стенда (синтетичний трафік, 1 не-NUMA хост `x86_64`), які зараз живуть окремо в `Strategy.md`.
5. **`[CLARIFY IN ORIGINAL #5]` — Позначення $V_L / V_{zah}$ (`Apparatus.md`, `Мета` і `H1`):** індекс `zah` походить від українського *«загальна»* (`D02`). Для української дисертації позначення коректне, але для англомовної статті варто або явно пояснити транслітерацію, або нормалізувати нотацію (наприклад, $R_{\text{native}} / R_{\text{total}}$) із посиланням на `D02`.
