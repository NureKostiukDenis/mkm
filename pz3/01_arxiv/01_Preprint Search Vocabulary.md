# ПРОМПТ

```
ROLE
Виступай як науковий бібліограф з інженерії програмного забезпечення та машинного навчання, який добре знає arXiv.
МОЯ ТЕМА

-**UA:** Емпірична оцінка продуктивності та патерни ізоляції пулу носіїв віртуальних потоків JVM при нативній взаємодії через FFM і JNI (JDK 21–25).
-**EN:** Empirical Performance Evaluation and Carrier-Pool Isolation Patterns for JVM Virtual Threads Across FFM and JNI Boundaries (JDK 21–25).
      
RESEARCH PROBLEM
У високонавантажених JVM-системах із віртуальними потоками (Project Loom) навіть після переходу з JDK 21 на JDK 25 (JEP 491) та заміни традиційного JNI на Panama FFM API зберігається проблема закріплення потоків-носіїв (*carrier pinning*) на межі **JVM ↔ Native**. Блокуючі системні виклики в C/C++ (очікування I/O або mutex), тривалі CPU-bound нативні функції та зворотні виклики (*upcall callbacks*, JVM → C → Java) утримують спільні потоки-носії `ForkJoinPool`, а окремі операції файлового I/O виступають додатковим фактором ризику. Щойно кількість таких одночасних викликів перевищує розмір пулу носіїв, виникає його голодування та каскадне зростання хвостових затримок ($P_{95}$, $P_{99}$) сусідніх сокетних операцій, яке маскується середніми метриками й може підсилюватися паузами GC.

Водночас прикладні механізми захисту пулу носіїв породжують кількісно недосліджені компроміси: розширення пулу носіїв (`parallelism`/`maxPoolSize`) збільшує витрати резидентної пам'яті (**RSS** через нативні стеки потоків ОС і off-heap буфери) та частоту перемикань контексту, тоді як семафорний **Bulkhead + backpressure** і виділений пул платформних потоків потребують точного обмеження конкурентності, щоб уникати переповнення черг. Наразі відсутні відтворювані емпіричні дані щодо критичної межі стійкості планувальника на `JDK 21` проти `JDK 25` та порівняльної ефективності патернів ізоляції за хвостовими затримками ($P_{99}$), подіями `JFR (jdk.VirtualThreadPinned)`, впливом GC і витратами пам'яті (**Heap** та **RSS/NMT**).

RESEARCH GAP
1. **Чітко розмежувати природу нативного блокування:** окремо тестувати блокуючий системний виклик у C (наприклад, очікування на I/O/mutex) та CPU-bound нативну функцію + **upcall callback** (JVM → C → Java), не підміняючи їх `Thread.sleep()`.
2. **Зафіксувати або варіювати GC як контрольовану змінну:** взяти до уваги урок `M1` і контролювати `G1GC` / `ZGC` через JMX Exporter (як у `M13`), щоб паузи GC не спотворювали `P99` сусіднього I/O.
3. **Розширити набір метрик за межі Heap і середніх значень:** додати події **JFR (`jdk.VirtualThreadPinned`)**, **RSS + NMT (off-heap / нативні стеки)**, **перемикання контексту ОС**, `P50/P95/P99/P99.9` і `goodput`.
4. **Сформувати 4 сильні baselines у межах однієї JVM:** (1) без ізоляції (`ForkJoinPool` за замовчуванням); (2) семафорний Bulkhead + Backpressure із таймаутом; (3) виділений `FixedThreadPool` платформних потоків; (4) розширений пул носіїв (`jdk.virtualThreadScheduler.parallelism` / `maxPoolSize`).
5. **Запозичити 5-сегментну структуру `M13` + повторюваність `M2`:** проводити серії по **15–30 прогонів** із повним перезапуском контейнера JVM, чітким JIT-прогрівом та обчисленням медіани й довірчих інтервалів.
6. **Роль файлового I/O:**  як окремий фактор ризику, щоб не перевантажити матрицю експерименту.

KEYWORDS
1. **Backpressure** (зворотний тиск)
2. **Thread pool** (пул потоків)
3. **JVM (Java Virtual Machine)**
4. **High-load systems** (високонавантажені системи)
5. **Asynchronous processing** (асинхронна обробка)
6. **Reactive programming** (реактивне програмування)
7. **Tail latency (P95 / P99)** (хвостова затримка)
8. **Throughput / Goodput** (пропускна здатність)
9. **Queue depth** (глибина черги)
10. **Bounded queue / Channel** (обмежена черга / канал)
11. **Producer–Consumer pattern** (патерн «Продюсер–Споживач»)
12. **CPU-bound vs I/O-bound** (розмежування обчислювальних та I/O-операцій)
13. **Event Loop / Thread blocking** (блокування циклу подій / потоку)
14. **Garbage Collection (GC) pauses** (паузи збирача сміття)
15. **Native memory / Off-heap / GPU VRAM** (некерована нативна пам'ять)
16. **JNI / JCuda / Native calls** (нативні виклики з JVM)
17. **Lock-free ring buffer (LMAX Disruptor)** (безблокувальний кільцевий буфер)
18. **Throttling & Rate limiting** (темпорегуляція)
19. **Batching** (пакетування / агрегація)
20. **Virtual Threads (Project Loom)** (віртуальні потоки)
21. **ZIO / ZStream** (функціональні реактивні потоки)
22. **Apache Kafka / RabbitMQ / Pulsar** (брокери повідомлень)
23. **Gray failures & Differential observability** («сірі відмови»)
24. **Chaos Engineering / Fault injection (`tc netem`)** (ін'єкція збоїв)
25. **SLO / SLI** (цільові показники та індикатори якості)
26. **Robust statistics (MAD, EWMA)** (робастна статистика)
27. **MTTR (Mean Time To Recovery)** (середній час відновлення)
28. **Context switching overhead** (витрати перемикання контексту)
29. **Graceful degradation** (плавна деградація)
30. **Prometheus & Grafana (JMX Exporter)** (моніторинг та візуалізація JVM)

TASK
Сформуй пошуковий словник для препринт-архівів (arXiv, Hugging Face Papers, OpenReview, TechRxiv).
1.Для кожного з груп A–E (проблема, метод, артефакт, оцінювання, контекст) дай англійські терміни, синоніми з різних спільнот (software engineering, machine learning, security, HCI), скорочення.
2.Запропонуй 3–6 категорій arXiv і поясни, чому кожна релевантна.
3.Склади 10 запитів у синтаксисі arXiv з префіксами ti:, abs:, cat: і операторами AND, OR, ANDNOT.
4.Склади 5 коротких запитів природною мовою для пошуку в Hugging Face Papers.
5.Назви 3–5 термінів, які можуть дати багато шуму, і як їх обмежити.
RULES
Не вигадуй конкретні статті, авторів чи ідентифікатори arXiv.
Якщо згадуєш можливу роботу, познач UNVERIFIED.
OUTPUT
A. Таблиця термінів
B. Категорії arXiv
C. 10 arXiv queries
D. 5 HF queries
E. Шумові терміни
```

# РЕЗУЛЬТАТ

## A. Таблиця термінів (групи A–E)

| Група | Англійські терміни | Синоніми зі спільнот (SE, ML, Security, HCI) | Скорочення |
| :--- | :--- | :--- | :--- |
| **A. Проблема** | `carrier thread pinning`, `carrier-pool starvation`, `tail latency degradation`, `native boundary blocking`, `upcall callback blocking`, `head-of-line blocking`, `bottleneck relocation`, `GC pause amplification`, `context switching overhead` | **SE:** `thread-pool exhaustion`, `scheduler saturation`, `cascading failure`, `noisy neighbor`, `silent degradation`, `gray failure`<br>**ML:** `serving tail spike`, `straggler delay`, `queueing delay`, `worker thread stall`<br>**Security:** `resource-exhaustion DoS`, `FFI boundary lockup`, `thread starvation attack`<br>**HCI:** `user-perceived latency`, `responsiveness degradation`, `interactive jank` | `HoL`, `P95`, `P99`, `P99.9`, `DoS`, `GC`, `SLO` |
| **B. Метод** | `backpressure`, `semaphore bulkhead`, `admission control`, `concurrency limiting`, `load shedding`, `platform-thread offloading`, `carrier-pool scaling`, `bounded queue`, `graceful degradation`, `adaptive feedback control` | **SE:** `overload control`, `resource isolation`, `rate limiting`, `throttling`, `circuit breaker`, `fault containment`<br>**ML:** `dynamic batching`, `inference throttling`, `online concurrency tuning`, `RL-based autoscaling`<br>**Security:** `compartmentalization`, `sandboxing`, `quota enforcement`, `mediated native gateway`<br>**HCI:** `priority scheduling for interactive requests`, `adaptive QoS management` | `AC`, `RL`, `AIMD`, `QoS`, `ESE`, `DSR`, `DoE` |
| **C. Артефакт** | `benchmark harness`, `isolation wrapper`, `ForkJoinPool`, `dedicated platform thread pool`, `M:N thread scheduler`, `user-level / virtual threads`, `decision framework`, `lock-free ring buffer` | **SE:** `reproducible testbed`, `workload generator`, `resilience library`, `bulkhead middleware`, `green threads`, `fibers`, `coroutines`<br>**ML:** `evaluation harness`, `model-serving scheduler`<br>**Security:** `FFI wrapper`, `sandboxed executor`, `multi-tenant runtime`<br>**HCI:** `developer decision aid`, `latency-critical backend` | `JVM`, `VT`, `FJP`, `JMH` |
| **D. Оцінювання** | `tail latency quantiles`, `throughput`, `goodput`, `memory footprint (Heap / RSS / NMT)`, `pinning telemetry`, `queue depth`, `confidence intervals`, `non-steady-state analysis`, `robust statistics` | **SE:** `empirical performance evaluation`, `microbenchmarking`, `reproducibility`, `coordinated omission correction`, `JIT warmup`<br>**ML:** `serving latency`, `QPS`, `ablation study`, `variance analysis`<br>**Security:** `stress-test resilience`, `mean time to recovery`, `fault injection`<br>**HCI:** `response-time SLA compliance`, `Quality of Experience`, `Apdex` | `P50`, `P95`, `P99`, `RSS`, `NMT`, `JFR`, `CI`, `MAD`, `MTTR`, `SLI`, `QoE` |
| **E. Контекст** | `Java Virtual Threads (Project Loom)`, `Panama FFM API`, `Java Native Interface`, `JDK 21 / JDK 25 (JEP 491)`, `mixed I/O workload (socket & file I/O)`, `CPU-bound vs I/O-bound`, `G1GC / ZGC`, `high-load server` | **SE:** `managed runtime`, `cross-language interop`, `C/C++ ABI`, `reactive streams`, `microservices`, `producer-consumer pipeline`<br>**ML:** `high-throughput inference serving`, `native library bindings`<br>**Security:** `memory-safe FFI`, `cross-language memory safety`, `multi-tenant cloud`<br>**HCI:** `real-time user-facing services` | `JDK`, `LTS`, `JNI`, `FFM`, `FFI`, `ABI`, `I/O`, `JIT` |

---

## B. Категорії arXiv

1. **`cs.SE` (Software Engineering)** — основна категорія для емпіричної інженерії ПЗ (ESE), архітектурних патернів ізоляції й відмовостійкості (Bulkhead, backpressure, circuit breaker), бенчмаркінгу серверних систем та проєктно-орієнтованих досліджень (DSR).
2. **`cs.PF` (Performance)** — профільна категорія для оцінки хвостових затримок ($P_{95}/P_{99}$), goodput, глибини черг, теорії масового обслуговування, методології відтворюваного бенчмаркінгу та статистичного аналізу нестаціонарних вимірів.
3. **`cs.DC` (Distributed, Parallel, and Cluster Computing)** — охоплює конкурентне виконання, work-stealing планувальники, голодування пулів потоків, overload / admission control, load shedding та ізоляцію ресурсів у високонавантажених сервісах.
4. **`cs.PL` (Programming Languages)** — містить дослідження керованих рантаймів (HotSpot JVM, Project Loom), корутин і легких потоків, міжмовної взаємодії (JNI, FFI, Panama FFM), JIT-компіляції та впливу збирачів сміття (`G1GC`, `ZGC`).
5. **`cs.OS` (Operating Systems)** — релевантна для аналізу взаємодії користувацьких потоків ($M{:}N$) із блокувальними системними викликами ОС (сокетний/файловий I/O, mutex), перемикання контексту, CPU oversubscription та нативної пам'яті (`RSS`).
6. **`cs.CR` (Cryptography and Security)** *(допоміжна)* — корисна для пошуку робіт щодо ізоляції небезпечного нативного коду на межі FFI/JNI та захисту від вичерпання пулів потоків (resource-exhaustion DoS).

---

## C. 10 запитів у синтаксисі arXiv + посилання на arXiv API

1. **Віртуальні потоки Java, закріплення носіїв та голодування пулу:**
   ```text
   (ti:"virtual threads" OR abs:"virtual threads" OR abs:"Project Loom") AND (abs:"JVM" OR abs:"Java") AND (abs:"pinning" OR abs:"carrier" OR abs:"starvation") AND (cat:cs.SE OR cat:cs.PL OR cat:cs.DC OR cat:cs.PF)
   ```
   - API: https://export.arxiv.org/api/query?search_query=(ti:%22virtual+threads%22+OR+abs:%22virtual+threads%22+OR+abs:%22Project+Loom%22)+AND+(abs:%22JVM%22+OR+abs:%22Java%22)+AND+(abs:%22pinning%22+OR+abs:%22carrier%22+OR+abs:%22starvation%22)+AND+(cat:cs.SE+OR+cat:cs.PL+OR+cat:cs.DC+OR+cat:cs.PF)&max_results=100&sortBy=submittedDate&sortOrder=descending

2. **Порівняння JNI та Panama FFM / FFI у керованому рантаймі JVM:**
   ```text
   (ti:"JNI" OR abs:"JNI" OR abs:"Foreign Function" OR abs:"Panama") AND (abs:"Java" OR abs:"JVM") AND (abs:"overhead" OR abs:"performance" OR abs:"benchmark" OR abs:"latency") AND (cat:cs.PL OR cat:cs.SE OR cat:cs.PF)
   ```
   - API: https://export.arxiv.org/api/query?search_query=(ti:%22JNI%22+OR+abs:%22JNI%22+OR+abs:%22Foreign+Function%22+OR+abs:%22Panama%22)+AND+(abs:%22Java%22+OR+abs:%22JVM%22)+AND+(abs:%22overhead%22+OR+abs:%22performance%22+OR+abs:%22benchmark%22+OR+abs:%22latency%22)+AND+(cat:cs.PL+OR+cat:cs.SE+OR+cat:cs.PF)&max_results=100&sortBy=submittedDate&sortOrder=descending

3. **Легкі потоки ($M{:}N$), корутини, планування та продуктивність (широкий):**
   ```text
   (ti:"virtual threads" OR abs:"virtual threads" OR abs:"user-level threads" OR abs:"lightweight threads" OR abs:"coroutines" OR abs:"green threads") AND (abs:"scheduling" OR abs:"blocking" OR abs:"latency" OR abs:"throughput" OR abs:"performance") AND (cat:cs.DC OR cat:cs.OS OR cat:cs.PF OR cat:cs.PL OR cat:cs.SE)
   ```
   - API: https://export.arxiv.org/api/query?search_query=(ti:%22virtual+threads%22+OR+abs:%22virtual+threads%22+OR+abs:%22user-level+threads%22+OR+abs:%22lightweight+threads%22+OR+abs:%22coroutines%22+OR+abs:%22green+threads%22)+AND+(abs:%22scheduling%22+OR+abs:%22blocking%22+OR+abs:%22latency%22+OR+abs:%22throughput%22+OR+abs:%22performance%22)+AND+(cat:cs.DC+OR+cat:cs.OS+OR+cat:cs.PF+OR+cat:cs.PL+OR+cat:cs.SE)&max_results=100&sortBy=submittedDate&sortOrder=descending

4. **Backpressure, admission control та обмеження конкурентності для хвостових затримок:**
   ```text
   (ti:"backpressure" OR ti:"admission control" OR abs:"concurrency limit" OR abs:"load shedding") AND (abs:"tail latency" OR abs:"p99" OR abs:"overload") AND (cat:cs.DC OR cat:cs.SE OR cat:cs.PF) ANDNOT (abs:"fluid" OR abs:"aerodynamic" OR abs:"wireless")
   ```
   - API: https://export.arxiv.org/api/query?search_query=(ti:%22backpressure%22+OR+ti:%22admission+control%22+OR+abs:%22concurrency+limit%22+OR+abs:%22load+shedding%22)+AND+(abs:%22tail+latency%22+OR+abs:%22p99%22+OR+abs:%22overload%22)+AND+(cat:cs.DC+OR+cat:cs.SE+OR+cat:cs.PF)+ANDNOT+(abs:%22fluid%22+OR+abs:%22aerodynamic%22+OR+abs:%22wireless%22)&max_results=100&sortBy=submittedDate&sortOrder=descending

5. **Патерн Bulkhead, ізоляція пулів потоків і відмовостійкість:**
   ```text
   (abs:"bulkhead" OR abs:"thread pool isolation" OR abs:"resource isolation") AND (abs:"microservice" OR abs:"server" OR abs:"JVM" OR abs:"concurrency") AND (abs:"latency" OR abs:"resilience" OR abs:"starvation") AND (cat:cs.SE OR cat:cs.DC OR cat:cs.PF) ANDNOT (abs:"ship" OR abs:"aircraft" OR abs:"hull")
   ```
   - API: https://export.arxiv.org/api/query?search_query=(abs:%22bulkhead%22+OR+abs:%22thread+pool+isolation%22+OR+abs:%22resource+isolation%22)+AND+(abs:%22microservice%22+OR+abs:%22server%22+OR+abs:%22JVM%22+OR+abs:%22concurrency%22)+AND+(abs:%22latency%22+OR+abs:%22resilience%22+OR+abs:%22starvation%22)+AND+(cat:cs.SE+OR+cat:cs.DC+OR+cat:cs.PF)+ANDNOT+(abs:%22ship%22+OR+abs:%22aircraft%22+OR+abs:%22hull%22)&max_results=100&sortBy=submittedDate&sortOrder=descending

6. **Адаптивне керування конкурентністю зі зворотним зв'язком (closed-loop / SLO):**
   ```text
   (ti:"adaptive" OR abs:"feedback control" OR abs:"closed-loop") AND (abs:"concurrency" OR abs:"thread pool" OR abs:"overload control") AND (abs:"tail latency" OR abs:"SLO" OR abs:"goodput") AND (cat:cs.DC OR cat:cs.PF OR cat:cs.SE)
   ```
   - API: https://export.arxiv.org/api/query?search_query=(ti:%22adaptive%22+OR+abs:%22feedback+control%22+OR+abs:%22closed-loop%22)+AND+(abs:%22concurrency%22+OR+abs:%22thread+pool%22+OR+abs:%22overload+control%22)+AND+(abs:%22tail+latency%22+OR+abs:%22SLO%22+OR+abs:%22goodput%22)+AND+(cat:cs.DC+OR+cat:cs.PF+OR+cat:cs.SE)&max_results=100&sortBy=submittedDate&sortOrder=descending

7. **Head-of-line blocking, noisy neighbor, голодування та конкуренція ресурсів у планувальниках (широкий):**
   ```text
   (abs:"head-of-line blocking" OR abs:"noisy neighbor" OR abs:"thread starvation" OR abs:"oversubscription" OR abs:"resource contention") AND (abs:"thread pool" OR abs:"scheduler" OR abs:"concurrency") AND (cat:cs.OS OR cat:cs.DC OR cat:cs.PF OR cat:cs.SE) ANDNOT (abs:"LLM" OR abs:"large language model" OR abs:"GPU")
   ```
   - API: https://export.arxiv.org/api/query?search_query=(abs:%22head-of-line+blocking%22+OR+abs:%22noisy+neighbor%22+OR+abs:%22thread+starvation%22+OR+abs:%22oversubscription%22+OR+abs:%22resource+contention%22)+AND+(abs:%22thread+pool%22+OR+abs:%22scheduler%22+OR+abs:%22concurrency%22)+AND+(cat:cs.OS+OR+cat:cs.DC+OR+cat:cs.PF+OR+cat:cs.SE)+ANDNOT+(abs:%22LLM%22+OR+abs:%22large+language+model%22+OR+abs:%22GPU%22)&max_results=100&sortBy=submittedDate&sortOrder=descending

8. **Вплив пауз Garbage Collection (G1GC / ZGC) та методологія бенчмаркінгу JVM:**
   ```text
   (abs:"garbage collection" OR abs:"JMH" OR abs:"microbenchmark") AND (abs:"JVM" OR abs:"Java") AND (abs:"tail latency" OR abs:"warmup" OR abs:"reproducibility" OR abs:"steady state") AND (cat:cs.SE OR cat:cs.PF OR cat:cs.PL)
   ```
   - API: https://export.arxiv.org/api/query?search_query=(abs:%22garbage+collection%22+OR+abs:%22JMH%22+OR+abs:%22microbenchmark%22)+AND+(abs:%22JVM%22+OR+abs:%22Java%22)+AND+(abs:%22tail+latency%22+OR+abs:%22warmup%22+OR+abs:%22reproducibility%22+OR+abs:%22steady+state%22)+AND+(cat:cs.SE+OR+cat:cs.PF+OR+cat:cs.PL)&max_results=100&sortBy=submittedDate&sortOrder=descending

9. **Межа FFI / JNI / Panama / CGO у керованих рантаймах (збалансований):**
   ```text
   (abs:"foreign function interface" OR abs:"foreign function" OR abs:"JNI" OR abs:"FFI" OR abs:"CGO" OR abs:"Panama") AND (abs:"Java" OR abs:"JVM" OR abs:"runtime" OR abs:"managed" OR abs:"isolation" OR abs:"overhead") AND (cat:cs.PL OR cat:cs.SE OR cat:cs.OS OR cat:cs.PF) ANDNOT (abs:"astronomy" OR abs:"exoplanet" OR abs:"telescope" OR abs:"blockchain" OR abs:"Android" OR abs:"malware")
   ```
   - API: https://export.arxiv.org/api/query?search_query=(abs:%22foreign+function+interface%22+OR+abs:%22foreign+function%22+OR+abs:%22JNI%22+OR+abs:%22FFI%22+OR+abs:%22CGO%22+OR+abs:%22Panama%22)+AND+(abs:%22Java%22+OR+abs:%22JVM%22+OR+abs:%22runtime%22+OR+abs:%22managed%22+OR+abs:%22isolation%22+OR+abs:%22overhead%22)+AND+(cat:cs.PL+OR+cat:cs.SE+OR+cat:cs.OS+OR+cat:cs.PF)+ANDNOT+(abs:%22astronomy%22+OR+abs:%22exoplanet%22+OR+abs:%22telescope%22+OR+abs:%22blockchain%22+OR+abs:%22Android%22+OR+abs:%22malware%22)&max_results=100&sortBy=submittedDate&sortOrder=descending

10. **Споживання пам'яті (memory footprint / off-heap / RSS) у керованих рантаймах та пулах потоків (широкий):**
    ```text
    (abs:"thread pool" OR abs:"virtual threads" OR abs:"JVM" OR abs:"managed runtime") AND (abs:"memory footprint" OR abs:"memory overhead" OR abs:"off-heap" OR abs:"RSS") AND (cat:cs.SE OR cat:cs.PF OR cat:cs.DC OR cat:cs.PL OR cat:cs.OS)
    ```
    - API: https://export.arxiv.org/api/query?search_query=(abs:%22thread+pool%22+OR+abs:%22virtual+threads%22+OR+abs:%22JVM%22+OR+abs:%22managed+runtime%22)+AND+(abs:%22memory+footprint%22+OR+abs:%22memory+overhead%22+OR+abs:%22off-heap%22+OR+abs:%22RSS%22)+AND+(cat:cs.SE+OR+cat:cs.PF+OR+cat:cs.DC+OR+cat:cs.PL+OR+cat:cs.OS)&max_results=100&sortBy=submittedDate&sortOrder=descending

---

## D. 5 коротких запитів природною мовою для Hugging Face Papers

1. `tail latency admission control SLO`
   - Web: https://huggingface.co/papers?q=tail+latency+admission+control+SLO
   - API: https://huggingface.co/api/papers/search?q=tail+latency+admission+control+SLO
2. `overload control load shedding latency`
   - Web: https://huggingface.co/papers?q=overload+control+load+shedding+latency
   - API: https://huggingface.co/api/papers/search?q=overload+control+load+shedding+latency
3. `backpressure queue scheduling throughput`
   - Web: https://huggingface.co/papers?q=backpressure+queue+scheduling+throughput
   - API: https://huggingface.co/api/papers/search?q=backpressure+queue+scheduling+throughput
4. `head-of-line blocking concurrency scheduling`
   - Web: https://huggingface.co/papers?q=head-of-line+blocking+concurrency+scheduling
   - API: https://huggingface.co/api/papers/search?q=head-of-line+blocking+concurrency+scheduling
5. `thread pool starvation bulkhead concurrency isolation`
   - Web: https://huggingface.co/papers?q=thread+pool+starvation+bulkhead+concurrency+isolation
   - API: https://huggingface.co/api/papers/search?q=thread+pool+starvation+bulkhead+concurrency+isolation

---

## E. Шумові терміни та способи їх обмеження

- **`pinning`**
  - *Джерело шуму:* фізика конденсованого стану (*vortex pinning* у надпровідниках), криптографія/безпека (*certificate pinning*), апаратна прив'язка процесів до ядер (*CPU pinning*).
  - *Як обмежити:* поєднувати через `AND` із `("virtual threads" OR "carrier" OR "JVM" OR "Loom")`, задавати `cat:cs.SE OR cat:cs.PL OR cat:cs.DC OR cat:cs.PF` і відсікати `ANDNOT (abs:"superconductor" OR abs:"certificate" OR abs:"vortex")`.
- **`backpressure`**
  - *Джерело шуму:* гідродинаміка, аеродинаміка, двигуни, а в мережах — маршрутизація пакетів (*backpressure routing* у бездротових сенсорних мережах).
  - *Як обмежити:* обмежувати категоріями `(cat:cs.SE OR cat:cs.DC OR cat:cs.PF)`, додавати `AND (abs:"tail latency" OR abs:"concurrency" OR abs:"queue" OR abs:"overload")` та `ANDNOT (abs:"fluid" OR abs:"aerodynamic" OR abs:"wireless")`.
- **`bulkhead`**
  - *Джерело шуму:* суднобудування, авіакосмічна інженерія та будівельна механіка.
  - *Як обмежити:* використовувати лише у зв'язці `AND (abs:"pattern" OR abs:"microservice" OR abs:"resilience" OR abs:"thread pool" OR abs:"isolation")` у `cat:cs.SE OR cat:cs.DC` з `ANDNOT (abs:"ship" OR abs:"aircraft" OR abs:"hull")`.
- **`FFI` / `FFM`**
  - *Джерело шуму:* в астрофізиці `FFI` означає *Full-Frame Image* (телескопи TESS/Kepler), а в ML `FFM` — *Field-aware Factorization Machines* або *Flow Matching*.
  - *Як обмежити:* використовувати повні фрази `"Foreign Function"` або поєднувати `("FFI" OR "FFM") AND ("Java" OR "JVM" OR "JNI" OR "C ABI")` у `cat:cs.PL OR cat:cs.SE OR cat:cs.OS` з `ANDNOT (abs:"exoplanet" OR abs:"factorization machine")`.
- **`fibers` / `virtual threads`**
  - *Джерело шуму:* `fibers` масово збігається з оптичними волокнами, матеріалознавством і нейробіологією; `virtual thread` інколи трапляється у VR/AR-моделюванні тканин.
  - *Як обмежити:* брати `"virtual threads"` у лапки, поєднувати `fibers` із `AND (abs:"scheduler" OR abs:"concurrency" OR abs:"runtime" OR abs:"JVM")` та обмежувати пошук категоріями `cat:cs.*`.
