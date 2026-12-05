---
Date: 2026-12-05
tags:
  - AI
Service: Notebook LLM
Model: Auto
---

# ПРОМПТ

```
З усіх джерел витягни і нормалізуй терміни.

Категорії:
A. Domain keywords
B. Problem keywords
C. Method keywords
D. Artifact keywords
E. Technology keywords
F. Evaluation keywords
G. Data/benchmark keywords

Для кожного:
- український термін;
- англійський;
- синоніми;
- частота;
- джерела;
- значення для моєї теми.

Окремо:
1. Top-30 keywords;
2. 10 термінів для пошуку статей;
3. 10 Boolean queries.
```

# РЕЗУЛЬТАТ

Нижче наведено нормалізований словник термінів, витягнутих з усіх 11 робіт корпусу, згрупований за 7 категоріями (A–G), а також рейтинг Top-30, пошукові терміни та Boolean-запити для наукових баз даних.

---

### A. Domain keywords (Предметна область)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Високонавантажені системи** | High-load systems | Highly loaded systems, high-performance systems, high-traffic systems | **6** | M1, M6, M7, M8, M12, M13 | Базовий контекст застосування пулів потоків JVM та механізмів контролю навантаження. |
| **Розподілені системи та мікросервіси** | Distributed systems & microservices | Event-driven architecture (EDA), cloud-native systems | **6** | M2, M4, M6, M7, M8, M11 | Середовище, де вузол на JVM взаємодіє із зовнішніми або нативними сервісами під змінним трафіком. |
| **Паралельні та конкурентні обчислення** | Parallel & concurrent computing | Concurrency, multithreading, parallel execution | **6** | M1, M4, M5, M7, M9, M12 | Фундамент роботи пулів потоків, синхронізації та розподілу задач між ядрами CPU/GPU. |
| **Хмарні обчислення** | Cloud computing | Cloud infrastructure, public cloud, IaaS/PaaS | **4** | M2, M4, M9, M13 | Цільове середовище розгортання JVM-сервісів із обмеженими ресурсами контейнерів (CPU/RAM). |
| **Асинхронне та реактивне програмування** | Asynchronous & reactive programming | Non-blocking I/O, FRP, event-driven processing | **5** | M1, M7, M8, M12, M13 | Парадигма, у якій критично потрібен backpressure при переході до блокуючих нативних викликів. |
| **Інтернет речей та потокова телеметрія** | IoT & streaming telemetry | LPWAN, NB-IoT, LoRaWAN, sensor networks | **3** | M4, M13, M9 | Типове джерело нерівномірних потоків подій, що перевантажують шлюзи та пули обробки. |
| **Глибоке навчання на GPU** | GPU-accelerated deep learning | Neural network training, tensor computations | **1** | M5 | Приклад важких нативних обчислень (CUDA/JCuda), що викликаються з JVM. |

---

### B. Problem keywords (Проблеми та вузькі місця)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Дефіцит зворотного тиску / переповнення черг** | Backpressure deficit / queue overflow | Buffer bloat, unbounded queue growth, memory exhaustion | **5** | M6, M7, M11, M12, M13 | **Центральна проблема** роботи: дисбаланс між швидкістю генерації запитів і пропускною здатністю нативного шару. |
| **Блокування потоків та циклу подій** | Thread / Event Loop blocking | Thread starvation, blocking I/O, thread-per-request bottleneck | **4** | M1, M7, M8, M12 | Нативні виклики (JNI/FFM) блокують потоки JVM або event-loop, якщо не ізольовані в окремому пулі. |
| **Надмірні витрати пам’яті та тиск на GC** | Memory overhead & GC pressure | Heap exhaustion, OutOfMemoryError, Gen 0/1/2 allocations, memory thrashing | **5** | M1, M2, M5, M9, M12 | Вичерпання heap/off-heap пам’яті та паузи GC спотворюють затримки й провокують каскадні відмови. |
| **Відсутність контролю GC над нативною пам’яттю** | Unmanaged native memory leak | GPU VRAM leak, off-heap memory exhaustion, fatal JVM error | **1** | M5 | Пряма причина фатальних збоїв JVM при неконтрольованому потоці викликів у нативний код. |
| **«Сірі відмови» та диференційована спостережуваність** | Gray failures & differential observability | Latent performance degradation, CPU starvation, flaky I/O | **2** | M2, M13 | Нативний шар може деградувати (зависати), поки стандартні health checks JVM показують «Healthy». |
| **Розмивання хвостових затримок середніми метриками** | Tail latency masking | Average latency fallacy, data poisoning, heavy tails | **4** | M2, M7, M12, M13 | Під час перевантаження черги росте саме P95/P99, що невидимо за середнім часом відповіді. |
| **Невизначеність JIT-компіляції та накладні витрати синхронізації** | JIT uncertainty & synchronization overhead | Dynamic optimization variance, lock contention, race conditions | **3** | M5, M9, M12 | Впливає на стабільність вимірювань часу виконання нативних обгорток у JVM. |

---

### C. Method keywords (Методи та архітектурні підходи)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Зворотний тиск (Backpressure)** | Backpressure | Flow control, demand-driven pulling, backpressure preservation | **4** | M7, M11, M12, M13 | **Ключовий метод** регулювання темпу подачі задач у пул потоків нативних викликів. |
| **Обмежені черги та пули потоків** | Bounded queues & thread pools | Producer-consumer, concurrency control, worker threads, bounded channels | **5** | M1, M7, M9, M11, M12 | Базовий механізм ізоляції та лімітування одночасних нативних викликів. |
| **Розмежування I/O-bound та CPU-bound операцій** | I/O-bound vs CPU-bound decoupling | Dedicated worker pool, offloading heavy tasks | **2** | M1, M7 | Обґрунтовує винесення важких нативних обчислень із реактивного event-loop у спеціалізований пул. |
| **Регулювання темпу та батчинг** | Rate limiting / Throttling & Batching | Token bucket, groupedWithin, delta encoding, adaptive pacing | **2** | M13, M7 | Спосіб зниження частоти перетинів межі JVM ↔ Native (JNI overhead) шляхом агрегації викликів. |
| **Автономний контур управління MAPE-K** | MAPE-K feedback loop | Self-healing, auto-remediation, adaptive control loop | **2** | M2, M13 | Концептуальна модель для динамічної зміни розміру пулу або порогів backpressure за телеметрією. |
| **Робастне статистичне оцінювання каналу/навантаження** | Robust statistical estimation | MAD, Hampel identifier, EWMA smoothing | **2** | M2, M13 | Фільтрація шуму та викидів у часі виконання нативних функцій без «отруєння даних». |
| **Моделювання через системи масового обслуговування (СМО)** | Queuing theory modeling | M/M/1, M/M/c, setup time / cold start queuing | **1** | M2 | Математичний апарат для аналітичного розрахунку довжини черги та затримки перед пулом потоків. |
| **Неблокуюча (lock-free) конвеєрна обробка** | Lock-free pipeline processing | Ring buffer, single-writer principle, WAITING-strategy | **1** | M11 | Альтернатива блокуючим чергам (`BlockingQueue`) для мінімізації накладних витрат у JVM. |
| **Злиття ядер та оптимізація нативних викликів** | Kernel fusion & native optimization | BLAS offloading, JNI native kernels | **1** | M5 | Зменшує кількість переходів JVM→GPU/C++, знижуючи тиск на пул потоків. |

---

### D. Artifact keywords (Створені артефакти та прототипи)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Експериментальний тестовий стенд / платформа бенчмаркінгу** | Experimental testbed / benchmarking platform | Load testing harness, network emulation testbed | **6** | M1, M2, M6, M7, M8, M13 | Необхідний артефакт для відтворюваного тестування політик backpressure під піковим навантаженням. |
| **Програмний прототип шлюзу / рушія / сервісу** | Software prototype | Custom library, adaptive gateway, simulation engine | **8** | M1, M2, M5, M7, M8, M9, M11, M13 | Цільова реалізація диспетчера нативних викликів на JVM із керованим пулом. |
| **Алгебра політик та формальна модель** | Policy algebra & formal model | Denotational semantics, queuing model, contractive controller | **2** | M2, M13 | Зразок формалізації інваріантів стабільності черги для наукової новизни роботи. |
| **Стек моніторингу та візуалізації SLI/SLO** | Observability & monitoring stack | Telemetry dashboard, Prometheus/Grafana stack | **3** | M1, M7, M13 | Засіб фіксації метрик JVM (heap, GC, active threads) та черг у реальному часі. |

---

### E. Technology keywords (Технологічний стек)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Віртуальна машина Java (JVM)** | Java Virtual Machine (JVM) | HotSpot JVM, OpenJDK, Java 21 / JDK 1.8 | **6** | M1, M4, M5, M9, M11, M13 | Безпосереднє середовище виконання об’єкта вашого дослідження. |
| **Мови екосистеми JVM (Kotlin, Scala, Java)** | JVM languages (Kotlin, Scala, Java) | Functional JVM, coroutines | **4** | M1, M5, M6, M13 | Інструментарій реалізації пулів потоків, реактивних потоків та JNI-обгорток. |
| **Java Native Interface (JNI) / CUDA / JCuda** | JNI / CUDA / JCuda | Native bindings, cuBLAS, cuDNN, OpenBLAS, ND4J | **1** | M5 | **Ключовий технологічний міст** між керованим кодом JVM і нативними викликами. |
| **ZIO / ZStream та Spring Reactor / Netty** | ZIO (ZStream) & Spring Reactor (Netty) | Reactive Streams, non-blocking runtime | **2** | M1, M13 | Промислові реактивні бібліотеки JVM із підтримкою композиційного backpressure. |
| **LMAX Disruptor** | LMAX Disruptor | Lock-free ring buffer | **1** | M11 | Високопродуктивний буфер для передачі подій у JVM із природним backpressure. |
| **Брокери повідомлень (Kafka, RabbitMQ, Pulsar)** | Message brokers (Kafka, RabbitMQ, Pulsar) | Event streaming, AMQP, MQTT (Mosquitto) | **6** | M1, M6, M7, M8, M11, M13 | Зовнішнє джерело подій/повідомлень, що подаються на вхід JVM-обробника. |
| **Контейнеризація та оркестрація (Docker, Kubernetes)** | Containerization & orchestration (Docker, Kubernetes) | Docker Compose, GKE, Nginx | **5** | M6, M7, M8, M9, M13 | Середовище ізоляції ресурсів (ліміти CPU/RAM) під час навантажувальних тестів. |
| **Інструменти профілювання та навантаження (VisualVM, JMX, Prometheus, Grafana, k6, tc netem)** | Profiling & load tools | BenchmarkDotNet, Chaos Mesh, LitmusChaos | **6** | M1, M2, M6, M7, M12, M13 | Інструментарій для вимірювання GC, потоків, затримок та ін’єкції затримок у нативний/мережевий шар. |
| **Екосистема .NET / C# та Node.js / Go (для порівняння)** | .NET (Channels, IAsyncEnumerable), Node.js (BullMQ), Go (gRPC) | CLR, Worker Threads, Goroutines | **3** | M7, M8, M12 | Референтні моделі конкурентності (`Channel.CreateBounded`, worker threads) для порівняння з JVM. |

---

### F. Evaluation keywords (Метрики та критерії оцінювання)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Затримка та хвостові перцентилі (P95, P99)** | Latency & tail percentiles (P95, P99) | Response time, turnaround time, RTT, acknowledgment latency | **6** | M2, M6, M7, M8, M12, M13 | Головний індикатор накопичення черги перед нативним пулом під час сплесків трафіку. |
| **Пропускна здатність** | Throughput / Goodput | Requests per second (RPS), messages/s, MB/s | **5** | M6, M8, M11, M12, M13 | Оцінює корисну роботу пулу потоків без деградації через переключення контексту. |
| **Глибина черги** | Queue depth | Buffer occupancy, avg/max queue size | **1** | M13 | Пряма метрика ефективності механізму backpressure (запобігання необмеженому росту черги). |
| **Споживання пам’яті та активність GC** | Memory footprint & GC overhead | Heap size, allocated bytes, Gen 0/1/2, GC pauses / NumGC | **4** | M1, M8, M9, M12 | Показує ціну буферизації в JVM heap та ефективність контролю над off-heap/нативною пам’яттю. |
| **Утилізація CPU та кількість потоків** | CPU utilization & thread count | Live/daemon threads, NumGoroutines | **3** | M1, M8, M9 | Дозволяє виявити thread starvation, зайве паркування потоків або перевантаження ядер. |
| **Прискорення та вартість ресурсів** | Speedup & cost-efficiency | Speedup factor, cost per speedup unit | **2** | M5, M9 | Важливо при порівнянні нативного прискорення (JNI/CUDA) з чистою JVM-реалізацією. |
| **Середній час відновлення та частка втрат** | MTTR & packet/task loss rate | Time to detection (\\(t_{det}\\)), recovery time, drop rate | **3** | M2, M6, M13 | Оцінює поведінку системи при застосуванні стратегій `drop` або відновленні після перевантаження. |

---

### G. Data / benchmark keywords (Дані та тестові набори)

| Український термін | Англійський | Синоніми | Частота (з 11) | Джерела | Значення для моєї теми |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Синтетичні навантажувальні профілі** | Synthetic workload profiles | Step stress, bursty/spike traffic, warmup/outage/recovery | **4** | M6, M7, M8, M13 | Сценарії генерації тиску на пул потоків для перевірки спрацьовування backpressure. |
| **Бенчмарк DEVStone (HO-моделі, Dhrystones)** | DEVStone benchmark | Synthetic CPU delay models | **1** | M9 | Зручний патерн контрольованого CPU-навантаження для імітації тривалості нативних викликів. |
| **Набори зображень MNIST та FashionMNIST** | MNIST & FashionMNIST datasets | 28×28 grayscale images (60k/10k) | **1** | M5 | Реальне тензорне навантаження для тестування JNI/CUDA-викликів із JVM. |
| **Часові ряди телеметрії / біржових свічок** | Telemetry & market time-series | NB-IoT/LoRaWAN profiles, BTCUSDT OHLCV, sliding window | **2** | M2, M11, M13 | Потокові дані для тестування конвеєрів (`Disruptor`, `ZStream`) під змінним темпом. |
| **Обчислювальний бенчмарк (Fibonacci / матричні операції)** | Computational microbenchmark | Recursive Fibonacci, matrix multiplication/transposition | **2** | M5, M7 | Синтетичне CPU-bound навантаження для порівняння синхронної та пулової обробки. |
| **Записи реляційної БД (96 000 записів)** | Relational DB dataset | MySQL records, 100k chat messages | **2** | M1, M12 | Набір даних для тестування I/O-bound взаємодії з пулом потоків. |

---

## Окремі вибірки

### 1. Top-30 keywords (найвагоміші терміни корпусу)

1. **Backpressure** (Зворотний тиск)
2. **JVM (Java Virtual Machine)**
3. **Thread Pool** (Пул потоків)
4. **Latency (P95 / P99)** (Затримка та хвостові перцентилі)
5. **Throughput** (Пропускна здатність)
6. **Asynchronous Processing** (Асинхронна обробка)
7. **Reactive Programming** (Реактивне програмування)
8. **Garbage Collection (GC)** (Збирання сміття)
9. **Memory Allocation / Overhead** (Витрати пам’яті)
10. **Bounded Queue / Channel** (Обмежена черга / канал)
11. **CPU-bound vs I/O-bound** (Розмежування типів навантаження)
12. **Native Calls / JNI / CUDA** (Нативні виклики)
13. **Event Loop Blocking** (Блокування циклу подій)
14. **Thread Starvation / Blocking** (Виснаження / блокування потоків)
15. **Queue Depth** (Глибина черги)
16. **Concurrency Control** (Контроль конкурентності)
17. **Lock-free Ring Buffer (LMAX Disruptor)**
18. **Microservices** (Мікросервіси)
19. **Message Broker (Kafka, RabbitMQ, Pulsar, MQTT)**
20. **Fault Tolerance** (Відмовостійкість)
21. **Gray Failures** (Сірі відмови)
22. **Chaos Engineering (`tc netem`)** (Хаос-інженерія та емуляція мережі)
23. **MAPE-K Control Loop** (Автономний цикл управління)
24. **Graceful Degradation** (Плавна деградація)
25. **Throttling & Batching** (Регулювання темпу та батчинг)
26. **Docker / Kubernetes** (Контейнеризація та оркестрація)
27. **Coroutines / ZIO / Spring Reactor** (Корутини та реактивні рантайми)
28. **Off-heap / GPU Memory Leak** (Витік некерованої пам’яті)
29. **JIT Compilation** (JIT-компіляція)
30. **MTTR (Mean Time To Recovery)** (Середній час відновлення)

---

### 2. 10 термінів для пошуку наукових статей (IEEE, ACM, Scopus, Google Scholar)

1. `JVM native calls backpressure`
2. `JNI thread pool saturation`
3. `off-heap memory pressure JVM`
4. `Reactive Streams blocking native code`
5. `Project Panama FFM API concurrency` *(еволюція JNI в сучасній JVM)*
6. `tail latency P99 thread pool queueing`
7. `adaptive concurrency limits JVM`
8. `CUDA JNI overhead batching`
9. `metastable failures queue overflow`
10. `bounded queue graceful degradation`

---

### 3. 10 Boolean queries (готові запити для наукових баз)

1. `("JVM" OR "Java Virtual Machine") AND ("backpressure" OR "flow control") AND ("thread pool" OR "executor")`
2. `("JNI" OR "Java Native Interface" OR "Foreign Function") AND ("thread pool" OR "concurrency" OR "blocking")`
3. `("Reactive Streams" OR "Project Reactor" OR "ZIO" OR "Netty") AND ("blocking" OR "CPU-bound" OR "native")` AND `"backpressure"`
4. `("off-heap" OR "native memory" OR "GPU memory") AND ("JVM" OR "Java" OR "Scala") AND ("out of memory" OR "leak" OR "backpressure")`
5. `("thread pool" OR "worker pool") AND ("bounded queue" OR "ring buffer" OR "Disruptor") AND ("tail latency" OR "P99" OR "P95")`
6. `("adaptive concurrency" OR "dynamic thread pool") AND ("latency" OR "queue depth") AND ("JVM" OR "microservices")`
7. `("JNI" OR "JCuda" OR "native call") AND ("overhead" OR "batching" OR "throughput") AND ("JVM" OR "Scala" OR "Java")`
8. `("gray failure" OR "metastable failure") AND ("queue overflow" OR "thread starvation") AND ("self-healing" OR "throttling")`
9. `("Virtual Threads" OR "Loom" OR "coroutines") AND ("JNI" OR "native" OR "pinning") AND ("throughput" OR "latency")`
10. `("MAPE-K" OR "feedback control") AND ("backpressure" OR "rate limiting") AND ("stream processing" OR "thread pool")`

---

🔍 Запит № 9 (`Virtual Threads` + `pinning` + `JNI/native`) особливо цінний у контексті суперечності між M11 (Java 21 Virtual Threads) та M5 (JNI/CUDA): можу сформувати короткий **план огляду літератури (Literature Review Protocol)** саме за цими 10 Boolean-запитами для першого розділу вашої роботи.