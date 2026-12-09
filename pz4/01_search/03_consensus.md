---
Date: 2026-12-09
tags:
  - AI
Service: Consensus
Model: Fast
Relevance:
Additional:
Related:
---

# PROMPT

```
The Java Foreign Function and Memory (FFM) API incurs lower call overhead than JNI for high-frequency native invocations.
```

From 2022 to 2026, Open access 

# Evidence on **FFM API** vs **JNI** Call Overhead

**Figure 1:** Consensus on FFM API versus JNI call overhead

The meter reflects a thin and largely indirect evidence base: no supplied paper runs a head-to-head FFM-versus-JNI invocation microbenchmark, and the closest quantitative result is a development-stage FFM measurement with no JNI comparator. The literature that does exist points in two directions — FFM reduces small-call overhead in one Java–Fortran library, but FFM native calls are markedly slower than alternatives in vector workloads.

## The One Direct Overhead Number

The strongest quantitative support comes from a Java float64 array library that invokes Fortran kernels through the FFM API, where separate development experiments reduced small contiguous-call overhead from approximately **201 ns to 17 ns** (Ray, 2026). That figure is an absolute FFM call cost, not a comparison against JNI, and the same study explicitly frames its results as identifying workload-dependent opportunities rather than a general language-level advantage (Ray, 2026). It is also a retrospective, single-machine study that was not peer reviewed, with unequal process-repetition protocols across languages and development-stage measurements (Ray, 2026), and no new performance experiment was run during manuscript preparation (Ray, 2026).

## Where FFM Native Calls Lose

|Workload|Reported FFM outcome|Source|
|---|---|---|
|Compute kernels with Java-array inputs|**6.0–17.5×** slower than Vector API (float)|(Терешко & Гороховський, 2026)|
|Per-vector native call (mmap scan)|Slower than **scalar Java**|(Терешко & Гороховський, 2026)|
|Arena.ofConfined in Native Image hot paths|**9.1–85.0×** slower than JIT|(Терешко & Гороховський, 2026)|
|Small contiguous calls (development)|Reduced to **~17 ns**|(Ray, 2026)|
|**Figure 2:** Reported FFM native-call performance across workload types|||

Native calls via the FFM Linker are ineffective for compute kernels with Java-array inputs, running 6.0–17.5× slower than the Vector API for float and 4.9–9.9× for double because of data-copying overhead, and never matching it at any tested size (Терешко & Гороховський, 2026). In an mmap embedding-scan scenario, a per-vector FFM native call is slower than scalar Java (Терешко & Гороховський, 2026), and Arena.ofConfined is a critical bottleneck in Native Image hot paths, 9.1–85.0× slower than JIT for float due to absent escape analysis and allocation elision in the AOT compiler (Терешко & Гороховський, 2026).

## Why the Comparison Is Hard to Isolate

A JNI-versus-JNA study found no observable difference between the two because over 95% of CPU time was spent in synchronous functions implemented by the native library rather than in Java methods (Weber et al., 2024). The same profiling explains the lack of JIT improvements, since only a small portion of runtime executes in optimizable Java code (Weber et al., 2024), and makes it unlikely that GraalVM would alleviate the problem (Weber et al., 2024). This is the key caveat for the claim: when the native callee dominates, binding-layer overhead differences are masked, so a high-frequency invocation benchmark must use trivial native bodies to expose them. A thesis comparing JNI, JNA, and the FFM API concluded that native functions are most suitable for larger computing tasks that do not require back-and-forth communication between Java and native code (Niklas, 2024), and that the first step should be finding bottlenecks in existing Java code rather than reaching for native calls (Niklas, 2024).

## What the FFM Evidence Does Establish

The FFM API was proposed to address the danger and brittleness of JNI and sun.misc.Unsafe for calling native libraries and processing native data (Wang, 2025). Across transformation cases it shows advantages in maintaining data-processing stability, simplifying coding structure, and improving compile performance (Wang, 2025), but it also produces unexpected problems such as compatibility errors when application code is complicated and sizable (Wang, 2025). These are ergonomic and safety gains, not invocation-cost measurements.

In short, the claim that FFM incurs **lower call overhead than JNI** for high-frequency invocations is **not established by this evidence base**. The only FFM overhead figure is a ~17 ns small-call cost with no JNI comparator (Ray, 2026), the study itself disclaims a general language-level advantage (Ray, 2026), and FFM native calls are demonstrably slower than alternatives in vector and per-call workloads (Терешко & Гороховський, 2026).

_These search results were found and analyzed using Consensus, an AI-powered search engine for research. Try it at [https://consensus.app](https://consensus.app). © 2026 Consensus NLP, Inc. Personal, non-commercial use only; redistribution requires copyright holders’ consent._

## References

Niklas, S. (2024). Improving Java Performance With Native Libraries. _[https://www.theseus.fi/handle/10024/853815](https://www.theseus.fi/handle/10024/853815)_.

Ray, H. (2026). NumJ: Evaluating Fusion, Memory Layout, and Reproducible Reductions in Java–Fortran Numerical Computing. _Zenodo (CERN European Organization for Nuclear Research)_. [https://doi.org/10.5281/zenodo.23270555](https://doi.org/10.5281/zenodo.23270555)

Wang, Q. (2025). Upgrading Memory Management: A Study of Java’s Nascent Foreign Function and Memory API. _eScholarship (California Digital Library)_.

Weber, A., Eichelberger, H., & Hildebrand, J. (2024). ADS Performance Revisited. _arXiv, abs/2410.15853_. [https://doi.org/10.48550/arxiv.2410.15853](https://doi.org/10.48550/arxiv.2410.15853)

Терешко, Д. С., & Гороховський, С. С. (2026). Vector Computations in GraalVM Using the Foreign Function & Memory API. _NaUKMA Research Papers Computer Science, 9_, 172-183. [https://doi.org/10.18523/2617-3808.2026.9.172-183](https://doi.org/10.18523/2617-3808.2026.9.172-183)


# PROMPT
From 2022 to 2026, Open access 

```
Semaphore-based backpressure with bounded concurrency prevents memory exhaustion and tail latency spikes under server overload.
```

# Yes, **bounded concurrency with admission control** prevents memory exhaustion and **tail-latency spikes** under overload.


**Figure 1:** Consensus on bounded concurrency preventing overload tail latency

The meter reflects strong agreement on the outcome, but the mechanism is rarely a literal semaphore: papers implement it as credit windows, token pools, backlog caps, or predictive admission, and the memory-exhaustion half of the claim is best supported in LLM-serving contexts where KV-cache growth is the binding constraint.

## Admission Control Bounds Latency

Capping in-flight work converts unbounded latency growth into a plateau. Idem's collaborative rejection keeps latency flat at ~1.3 ms once the reject threshold is reached, while systems without active rejection reach more than 600% of normal latency under four times their maximum throughput (Lawniczak & Distler, 2024). Token pools maintain bounded P99 TTFT for guaranteed workloads during overload while a baseline without admission control degrades to 19+ seconds (Cunningham, 2026), and with 16 slots against 22 slots of demand the running set stays at capacity while the waiting queue stays empty (Cunningham, 2026). Connex's credit-based backpressure enforces flow control before enqueue, preventing burst-induced buffer buildup (Lin et al., 2026), and reduces P99 tail spikes by up to 85% versus NCCL-based baselines while holding 100% goodput where baselines collapse to 0–28% (Lin et al., 2026). CARS reports roughly 43% improvement in P99 and 49% in P99.9 latency from congestion-aware scheduling with adaptive admission (Senapati, 2026), and an RL-tuned Istio circuit breaker substantially reduces tail latency under heavy overload relative to static and adaptive baselines (Raptis & Kousiouris, 2026).

## Memory Exhaustion as the Binding Constraint

In memory-constrained serving the failure mode is explicit: GPU memory cannot be safely overcommitted, and exceeding capacity forces eviction of in-progress requests, discarding accumulated computation (Ao et al., 2026). Rate-limited admission using an analytically derived eviction-free rate mitigates eviction cascades while keeping the system near full utilization (Ao et al., 2026), and relaxing the backlog cap increases queued work ~20.1× and worsens p99 latency ~17.6× with little throughput gain (Bhave et al., 2026). Metronome shows the collapse is a memory event: per-frame compute stays cheap until the block pool saturates and the scheduler stalls, and bounding resident state turns 14/20 collapsing runs into 0/20 (Meng & Li, 2026). CONCUR's agent-level admission control bounds aggregate cache pressure and improves throughput up to 4.09× (Chen et al., 2026), while KUNSERVE frees memory by dropping replicated parameters and cuts tail TTFT up to 72.2× (Cheng et al., 2026). SlotFlow's queue-theory backpressure reduces backlog ~73% and extends crash-free runtime 2.5× versus a control group that crashes or OOMs (Liu</p>, 2025), and TenonAgent's predictive admission reaches 100% task success at 8.6× memory oversubscription (Zhang et al., 2026).

## Implementation Variants and Caveats

| Mechanism | Reported effect | Source |
|---|---|---|
| Credit windows tied to buffer space | Bounded tail latency at CV=8 | (Lin et al., 2026) |
| Backlog-cap admission (DART-Q) | Doubling capacity: 97.64% → 0.98% miss rate | (Bhave et al., 2026) |
| Bouncer percentile-SLO admission | Admitted queries meet SLOs; high utilization | (Xu & Colmenares, 2023) |
| Pause-resume fallback (OrbitFlow) | P95 down 38%; SLO attainment up 62% | (Xinyue et al., 2026) |
| Targeted cancellation (Atropos) | P99 bounded at 1.16× baseline | (Hu et al., 2025) |
| Workload isolation (Pinot QWI) | Predictable tail latency, <1% overhead | (Chaganlal et al., 2026) |

**Figure 2:** Bounded-concurrency mechanisms and reported latency effects

The mechanism is not free. Connex notes that under light load explicit flow control may slightly reduce peak throughput, a cost described as fundamental to preventing buffer overflow and cascading timeouts (Lin et al., 2026). OrbitFlow's pause-resume raises end-to-end latency 12–21% as the price of higher throughput and SLO attainment (Xinyue et al., 2026), and Bouncer's starvation-avoidance variants stop starvation at the cost of more rejections and some SLO violations (Xu & Colmenares, 2023). Atropos shows that global-signal shedding alone misclassifies culprits: Protego bounds tail latency but must drop many non-problematic requests, cutting throughput (Hu et al., 2025). Delta Fair Sharing bounds well-behaved clients' tail spikes to δ time units where plain rate limits cannot (Griggs et al., 2026), and MD-ACC's admission throttling yields up to 2.1× throughput with better stability under high contention (Kanimozhi et al., 2026).

## References
 
X., Hong, H., Um, T., Lee, J., Choy, S., Lee, W. S., & Jeon, M. (2026). OrbitFlow: SLO-Aware Long-Context LLM Serving with Fine-Grained KV Cache Reconfiguration. *Proceedings of the VLDB Endowment, 19*, 1046-1059. https://doi.org/10.14778/3796195.3796214
 
Ao, R., Dong, J., Luo, G., & Simchi‐Levi, D. (2026). Service-Induced Congestion in Memory-Constrained LLM Serving. *arXiv, abs/2606.15555*. https://doi.org/10.48550/arxiv.2606.15555
 
Bhave, A., Choudhury, N., & Basu, K. (2026). DART-Q : A Deadline-Driven Framework for Real-Time QLDPC Decoding. *arXiv*. https://doi.org/10.48550/arxiv.2605.09142
 
Chaganlal, P., Guo, J., Vaidyanathan, V., Occhialini, D., Mandal, S., Subramaniam, S., Teotia, S., Li, T., Gao, X., & Zhang, F. (2026). Enhancing OLAP Resilience at LinkedIn. *arXiv, abs/2603.07382*. https://doi.org/10.48550/arxiv.2603.07382
 
Chen, Q., Ye, Z., Tang, T., Sun, P., Tian, B., Wang, G., Li, S., Wen, Y., Han, Z., & Zhang, T. (2026). CONCUR: High-Throughput Agentic Batch Inference of LLM via Congestion-Based Concurrency Control. *International Conference on Machine Learning, abs/2601.22705*. https://doi.org/10.48550/arxiv.2601.22705
 
Cheng, R., Lai, Y., Wei, X., Chen, R., & Chen, H. Z. (2026). KUNSERVE: Parameter-centric Memory Management for Efficient Memory Overloading Handling in LLM Serving. *European Conference on Computer Systems, abs/2412.18169*, 1244-1260. https://doi.org/10.1145/3767295.3769348
 
Cunningham, W. J. (2026). Token Management in Multi-Tenant AI Inference Platforms. *arXiv, abs/2603.00356*. https://doi.org/10.48550/arxiv.2603.00356
 
Griggs, T., Ponnapalli, S., Bali, D., W., DeLoye, J., Cheng, A., Hong, J., Crooks, N., Shenker, S. J., Stoica, I., & Zaharia, M. (2026). Delta Fair Sharing: Performance Isolation for Multi-Tenant Storage Systems. *arXiv, abs/2601.20030*. https://doi.org/10.48550/arxiv.2601.20030
 
Hu, C. Y., Zhang, Z., Liu, Y., Gu, Y., Lei, S., Kasikci, B., & Huang, P. (2025). Mitigating Application Resource Overload with Targeted Task Cancellation. *ACM SIGOPS Symposium on Operating Systems Principles (SOSP)*, 270-285. https://doi.org/10.1145/3731569.3764835
 
Kanimozhi, R., Mary, C. M., & Johnson, S. K. (2026). Stabilizing distributed OLTP under high contention via measurement-driven adaptive concurrency control. *Scientific Reports, 16*, 31471. https://doi.org/10.1038/s41598-026-60165-x
 
Lawniczak, L., & Distler, T. (2024). Targeting Tail Latency in Replicated Systems with Proactive Rejection. *International Middleware Conference*, 327-340. https://doi.org/10.1145/3652892.3700775
 
Lin, Y., Liu, V., Luo, T., Xu, C., & Ye, K. (2026). Connex: Endpoint Mobility Primitives for Dynamic LLM Serving. *ACM SIGCOMM Conference (SIGCOMM)*, 46-59. https://doi.org/10.1145/3789240.3829200
 
Liu</p>, <. (2025). SlotFlow: In-Memory File-Slot Orchestration and Adaptive Backpressure Mechanism for Constrained Edge Environments. *Academic Journal of Computing & Information Science, 8*. https://doi.org/10.25236/ajcis.2025.081108
 
Meng, J., & Li, B. (2026). Metronome: Bound the Cache, Keep the Beat for Real-Time Interaction Model Serving. *arXiv, abs/2607.02640*. https://doi.org/10.48550/arxiv.2607.02640
 
Raptis, E., & Kousiouris, G. (2026). Self-Adaptive Microservice Traffic Management: A Reinforcement Learning Approach to Circuit Breaking. *IEEE Transactions on Network and Service Management, 23*, 7158-7172. https://doi.org/10.1109/tnsm.2026.3728860
 
Senapati, C. (2026). Congestion-Aware RPC Scheduling for Tail-Latency Reduction in Hyperscale Distributed Systems. *International Journal of Engineering Science and Information Technology, 6*, 214-225. https://doi.org/10.52088/ijesty.v6i2.1949
 
Xu, H., & Colmenares, J. A. (2023). Admission Control with Response Time Objectives for Low-latency Online Data Systems. *arXiv, abs/2312.15123*. https://doi.org/10.48550/arxiv.2312.15123
 
Zhang, Y., Zhao, X., Huang, R., Xuan, L., Wang, D., Sun, S., Li, X., Lou, H., Cheng, G., Wang, N., & Liu, C. (2026). TenonAgent: Virtualizing Execution Residency for Memory-Oversubscribed LLM Agents. *arXiv*. https://doi.org/10.48550/arxiv.2611.00051
 


---

# Аналіз джерел Consensus (верифікація через OpenAlex)

Нижче зведено результати перевірки всіх **23 джерел** (5 для запиту 1 щодо FFM vs JNI та 18 для запиту 2 щодо bounded concurrency / backpressure) через OpenAlex API: для кожного джерела зафіксовано **тип дослідження**, **вибірку / стенд**, **відповідність або протилежність постановці запиту** та **релевантність (`0–7`)** до профілю огляду ПЗ4 (`01_Review Specification Critic.md`).

| Назва джерела | Висновок (тип дослідження, вибірка, суть) | Чи протилежний висновок | Релевантність (0–7) |
| --- | --- | --- | --- |
| **Запит 1:** *FFM API incurs lower call overhead than JNI for high-frequency native invocations* | | | |
| Терешко & Гороховський (2026) — *Vector Computations in GraalVM Using the Foreign Function & Memory API* (*NaUKMA Research Papers CS*, `10.18523/2617-3808.2026.9.172-183`) | **Тип:** емпіричний бенчмаркінг (JMH + AOT harness). **Вибірка:** 6 стратегій off-heap, 4 ядра лінійної алгебри, масиви 1K–1M на GraalVM CE 25 (i5-1240P, AVX2). **Суть:** нативні виклики через FFM Linker у 6,0–17,5× повільніші за Vector API через копіювання, а per-vector FFM повільніший за скалярну Java; `Arena.ofConfined` у AOT у 9,1–85× повільніший за JIT. | **ТАК** (показує програш FFM-викликів на частих/векторних операціях; прямого JNI-бейзлайну немає) | **6** |
| Weber et al. (2024) — *ADS Performance Revisited* (*arXiv / SSP*, `10.48550/arxiv.2410.15853`) | **Тип:** емпіричне порівняння (короткий звіт). **Вибірка:** 10 000 операцій читання/запису × 28 змінних (Java-JNA, Java-JNI, C++ до Beckhoff ADS). **Суть:** різниці між JNA, JNI та C++ не виявлено (~13,1 с), бо >95% часу витрачається всередині нативної бібліотеки ADS. | **ЧАСТКОВО** (непряме: немає FFM; застерігає, що довгий нативний код маскує різницю інтерфейсів) | **5** |
| Ray (2026) — *NumJ: Evaluating Fusion, Memory Layout, and Reproducible Reductions in Java–Fortran Numerical Computing* (*Zenodo препринт*, `10.5281/zenodo.23270555`) | **Тип:** ретроспективний нерецензований препринт (1 машина). **Вибірка:** 495 бенчмарк-зведень (масиви до $10^7$ float64, Java–Fortran FFM проти NumPy/Numba). **Суть:** на етапі розробки оверхед коротких FFM-викликів знижено з ~201 нс до ~17 нс, але без JNI-бейзлайну й із застереженням про залежність від навантаження. | **НІ (неповна підтримка)** (фіксує ~17 нс для FFM, але без порівняння з JNI) | **4** |
| Niklas (2024) — *Improving Java Performance With Native Libraries* (*дипломна робота Theseus.fi*, без DOI в OpenAlex) | **Тип:** кваліфікаційна робота (нерецензована). **Вибірка:** порівняльні кейси JNI, JNA, FFM. **Суть:** нативні виклики доцільні лише для великих обчислювальних задач без частих переходів Java ↔ Native. | **ТАК** (заперечує доцільність частих нативних викликів) | **3** |
| Wang (2025) — *Upgrading Memory Management: A Study of Java’s Nascent Foreign Function and Memory API* (*eScholarship*, без DOI в OpenAlex) | **Тип:** кейс-стаді міграції коду (нерецензоване). **Вибірка:** трансформаційні кейси міграції з JNI/`Unsafe` на FFM. **Суть:** підтверджує безпеку й ергономіку FFM, але виявляє проблеми сумісності у великому коді; оверхед викликів не вимірює. | **НІ (поза постановкою)** (не оцінює швидкість викликів) | **2** |
| **Запит 2:** *Semaphore-based backpressure with bounded concurrency prevents memory exhaustion and tail latency spikes under server overload* | | | |
| Hu et al. (2025) — *Mitigating Application Resource Overload with Targeted Task Cancellation (Atropos)* (*ACM SOSP 2025*, `10.1145/3731569.3764835`) | **Тип:** системне емпіричне дослідження. **Вибірка:** 6 великих застосунків, 16 реальних сценаріїв перевантаження. **Суть:** глобальне відкидання за чергами хибно скидає «жертв» і ріже throughput; точкове скасування «винуватців» утримує P99 в межах 1,16× бейзлайну з мінімальними втратами. | **ЧАСТКОВО** (критикує грубий глобальний backpressure, але підтверджує захист P99 та ресурсів) | **6** |
| Xu & Colmenares (2023) — *Admission Control with Response Time Objectives (Bouncer)* (*arXiv / ACM SIGMOD 2024*, `10.48550/arxiv.2312.15123`) | **Тип:** симуляція + експеримент у продакшн-системі. **Вибірка:** 1,5 млн запитів/прогін у симуляції + 5,5 млн запитів трафіку LIquid. **Суть:** контроль допуску за перцентилями утримує SLO при високій утилізації; але анти-голодування збільшує відхилення й частину порушень SLO. | **НІ** (підтверджує обмеження затримок; фіксує компроміс starvation avoidance) | **6** |
| Lawniczak & Distler (2024) — *Targeting Tail Latency in Replicated Systems with Proactive Rejection (Idem)* (*ACM Middleware 2024*, `10.1145/3652892.3700775`) | **Тип:** системне експериментальне дослідження. **Вибірка:** реплікований протокол Idem під 4× перевантаженням. **Суть:** колаборативне проактивне відхилення утримує затримку пласкою (~1,3 мс), тоді як без відхилення затримка зростає >600%. | **НІ** (підтверджує стримування сплесків хвостових затримок) | **5** |
| Raptis & Kousiouris (2026) — *Self-Adaptive Microservice Traffic Management: RL Circuit Breaking* (*IEEE TNSM 2026*, `10.1109/tnsm.2026.3728860`) | **Тип:** експериментальне дослідження (RL-контролер для Istio). **Вибірка:** Kubernetes-кластер, нестаціонарне відкрите навантаження (moderate/heavy overload). **Суть:** адаптивні ліміти з’єднань і черг суттєво знижують tail latency під важким перевантаженням при збереженні success rate. | **НІ** (підтверджує ефективність обмеження черг і конкурентності) | **5** |
| Kanimozhi et al. (2026) — *Stabilizing distributed OLTP under high contention (MD-ACC)* (*Scientific Reports 2026*, `10.1038/s41598-026-60165-x`) | **Тип:** експериментальне дослідження. **Вибірка:** розподілений OLTP-стенд проти 8 бейзлайнів (2PL, OCC, MVCC та ін.). **Суть:** адаптивний feedback-контроль із гістерезисом та admission throttling підвищує throughput до 2,1× і стабілізує виконання під високою конкуренцією. | **НІ** (підтверджує користь admission throttling під конкуренцією) | **5** |
| Chaganlal et al. (2026) — *Enhancing OLAP Resilience at LinkedIn (Pinot QWI)* (*arXiv 2026*, `10.48550/arxiv.2603.07382`) | **Тип:** індустріальний системний звіт (препринт). **Вибірка:** продакшн-кластери Apache Pinot (петабайтний OLAP у LinkedIn). **Суть:** Query Workload Isolation бюджетує CPU і пам’ять на рівні брокерів/серверів, забезпечуючи передбачувану tail latency з <1% оверхеду. | **НІ** (підтверджує ізоляцію ресурсів і захист tail latency; препринт) | **4** |
| Griggs et al. (2026) — *Delta Fair Sharing: Performance Isolation for Multi-Tenant Storage Systems* (*arXiv 2026*, `10.48550/arxiv.2601.20030`) | **Тип:** формально-експериментальне дослідження (препринт). **Вибірка:** FAIRDB (розширення RocksDB), мультитенантні буфери запису/кеші. **Суть:** показує, що звичайний rate limit не обмежує tail spikes при високих затримках витіснення; $\delta$-fairness обмежує сплески до $\delta$. | **ЧАСТКОВО** (вказує на слабкість простих лімітів при повільному витісненні ресурсів) | **4** |
| Senapati (2026) — *Congestion-Aware RPC Scheduling for Tail-Latency Reduction (CARS)* (*IJESTY 2026*, `10.52088/ijesty.v6i2.1949`) | **Тип:** trace-driven симуляція. **Вибірка:** fan-out мікросервісні RPC-навантаження. **Суть:** congestion-aware маршрутизація й адаптивний admission control знижують P99 на ~43% і P99.9 на ~49% проти EWMA. | **НІ** (підтверджує зниження P99, але рівень розподілених RPC) | **3** |
| Liu (2025) — *SlotFlow: In-Memory File-Slot Orchestration and Adaptive Backpressure* (*AJCIS 2025*, `10.25236/ajcis.2025.081108`) | **Тип:** експериментальне дослідження. **Вибірка:** однонодовий edge-стенд (`tmpfs`, DL-мікросервіси). **Суть:** backpressure за теорією черг зменшує backlog на ~73% і подовжує роботу без OOM у 2,5×. | **НІ** (підтверджує захист від OOM і черг, але домен edge DL-контейнерів) | **3** |
| Lin et al. (2026) — *Connex: Endpoint Mobility Primitives for Dynamic LLM Serving* (*ACM SIGCOMM 2026*, `10.1145/3789240.3829200`) | **Тип:** системне дослідження LLM-сервінгу. **Вибірка:** GPU-кластер LLM-інференсу проти NCCL. **Суть:** credit-based backpressure знижує P99 на 85% і тримає 100% goodput, але за легкого навантаження трохи знижує піковий throughput. | **НІ** (підтверджує механізм, але домен LLM/GPU — поза JVM) | **2** |
| Xinyue et al. (2026) — *OrbitFlow: SLO-Aware Long-Context LLM Serving* (*PVLDB 2026*, `10.14778/3796195.3796214`) | **Тип:** системне дослідження LLM-сервінгу. **Вибірка:** long-context LLM KV-cache serving. **Суть:** знижує P95 на 38% (+62% SLO), але pause-resume підвищує end-to-end latency на 12–21%. | **НІ** (підтверджує компроміс, але домен LLM KV-cache) | **1** |
| Cheng et al. (2026) — *KUNSERVE: Parameter-centric Memory Management* (*EuroSys 2026*, `10.1145/3767295.3769348`) | **Тип:** системне дослідження LLM-сервінгу. **Вибірка:** GPU-сервери LLM при перевантаженні пам’яті. **Суть:** звільнення пам’яті через дроп реплікованих параметрів скорочує tail TTFT до 72,2×. | **НІ** (підтверджує захист пам’яті, але домен LLM GPU) | **1** |
| Chen et al. (2026) — *CONCUR: High-Throughput Agentic Batch Inference of LLM* (*ICML 2026 / arXiv*, `10.48550/arxiv.2601.22705`) | **Тип:** системне дослідження LLM-агентів. **Вибірка:** агентний батч-інференс LLM. **Суть:** admission control на рівні агентів обмежує тиск на KV-cache і підвищує throughput до 4,09×. | **НІ** (підтверджує контроль тиску на пам’ять, але домен LLM) | **1** |
| Ao et al. (2026) — *Service-Induced Congestion in Memory-Constrained LLM Serving* (*arXiv 2026*, `10.48550/arxiv.2606.15555`) | **Тип:** аналітично-експериментальний препринт. **Вибірка:** моделі перевантаження GPU-пам’яті LLM. **Суть:** аналітичний rate-limited admission запобігає каскадам витіснення (eviction cascades) у пам’яті. | **НІ** (підтверджує захист від OOM/eviction, але LLM-препринт) | **1** |
| Cunningham (2026) — *Token Management in Multi-Tenant AI Inference Platforms* (*arXiv 2026*, `10.48550/arxiv.2603.00356`) | **Тип:** інженерний препринт. **Вибірка:** мультитенантний AI-інференс (16 слотів проти 22 попиту). **Суть:** токен-пули утримують обмежений P99 TTFT там, де бейзлайн деградує до 19+ с. | **НІ** (підтверджує слотове обмеження, але AI-інференс препринт) | **1** |
| Meng & Li (2026) — *Metronome: Bound the Cache, Keep the Beat* (*arXiv 2026*, `10.48550/arxiv.2607.02640`) | **Тип:** системний препринт. **Вибірка:** 20 прогонів real-time model serving. **Суть:** обмеження резидентного стану кешу прибирає колапс (14/20 → 0/20 збоїв). | **НІ** (підтверджує обмеження резидентної пам’яті, але model serving препринт) | **1** |
| Zhang et al. (2026) — *TenonAgent: Virtualizing Execution Residency for Memory-Oversubscribed LLM Agents* (*arXiv 2026*, `10.48550/arxiv.2611.00051`) | **Тип:** системний препринт. **Вибірка:** LLM-агенти при 8,6× oversubscription пам’яті. **Суть:** предиктивний admission досягає 100% успішності при перепідписці пам’яті. | **НІ** (підтверджує предиктивний допуск, але LLM-агенти препринт) | **1** |
| Bhave et al. (2026) — *DART-Q: A Deadline-Driven Framework for Real-Time QLDPC Decoding* (*arXiv 2026*, `10.48550/arxiv.2605.09142`) | **Тип:** апаратно-алгоритмічний препринт (квантова корекція помилок). **Вибірка:** симуляція реального часу QLDPC-декодування. **Суть:** зняття backlog cap збільшує чергу в 20,1× і P99 у 17,6×. | **НІ** (підтверджує backlog cap, але домен квантового декодування) | **0** |
