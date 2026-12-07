---
tags:
Related:
Date: 2026-12-05
---

----

## Моя тема:

Експериментальне дослідження продуктивності та розробка патернів ізоляції пулу носіїв віртуальних потоків при взаємодії через FFM та JNI під контрольованим навантаженням.

_(EN: Empirical Performance Evaluation and Carrier-Pool Isolation Patterns for Virtual Threads Across the FFM and JNI Boundary Under Controlled Pressure.)_

## Проблема:

У високонавантажених JVM-системах із віртуальними потоками (Project Loom) навіть після переходу з JDK 21 на JDK 25 (JEP 491) та заміни традиційного JNI на Panama FFM API зберігається проблема закріплення потоків-носіїв (*carrier pinning*) на межі **JVM ↔ Native**. Блокуючі системні виклики в C/C++ (очікування I/O або mutex), тривалі CPU-bound нативні функції та зворотні виклики (*upcall callbacks*, JVM → C → Java) утримують спільні потоки-носії `ForkJoinPool`, а окремі операції файлового I/O виступають додатковим фактором ризику. Щойно кількість таких одночасних викликів перевищує розмір пулу носіїв, виникає його голодування та каскадне зростання хвостових затримок ($P_{95}$, $P_{99}$) сусідніх сокетних операцій, яке маскується середніми метриками й може підсилюватися паузами GC.

Водночас прикладні механізми захисту пулу носіїв породжують кількісно недосліджені компроміси: розширення пулу носіїв (`parallelism`/`maxPoolSize`) збільшує витрати резидентної пам'яті (**RSS** через нативні стеки потоків ОС і off-heap буфери) та частоту перемикань контексту, тоді як семафорний **Bulkhead + backpressure** і виділений пул платформних потоків потребують точного обмеження конкурентності, щоб уникати переповнення черг. Наразі відсутні відтворювані емпіричні дані щодо критичної межі стійкості планувальника на `JDK 21` проти `JDK 25` та порівняльної ефективності патернів ізоляції за хвостовими затримками ($P_{99}$), подіями `JFR (jdk.VirtualThreadPinned)`, впливом GC і витратами пам'яті (**Heap** та **RSS/NMT**).

## Research gap (з ПЗ1, уточнений у ПЗ2):

1. **Чітко розмежувати природу нативного блокування:** окремо тестувати блокуючий системний виклик у C (наприклад, очікування на I/O/mutex) та CPU-bound нативну функцію + **upcall callback** (JVM → C → Java), не підміняючи їх `Thread.sleep()`.
2. **Зафіксувати або варіювати GC як контрольовану змінну:** взяти до уваги урок `M1` і контролювати `G1GC` / `ZGC` через JMX Exporter (як у `M13`), щоб паузи GC не спотворювали `P99` сусіднього I/O.
3. **Розширити набір метрик за межі Heap і середніх значень:** додати події **JFR (`jdk.VirtualThreadPinned`)**, **RSS + NMT (off-heap / нативні стеки)**, **перемикання контексту ОС**, `P50/P95/P99/P99.9` і `goodput`.
4. **Сформувати 4 сильні baselines у межах однієї JVM:** (1) без ізоляції (`ForkJoinPool` за замовчуванням); (2) семафорний Bulkhead + Backpressure із таймаутом; (3) виділений `FixedThreadPool` платформних потоків; (4) розширений пул носіїв (`jdk.virtualThreadScheduler.parallelism` / `maxPoolSize`).
5. **Запозичити 5-сегментну структуру `M13` + повторюваність `M2`:** проводити серії по **15–30 прогонів** із повним перезапуском контейнера JVM, чітким JIT-прогрівом та обчисленням медіани й довірчих інтервалів.
6. **Роль файлового I/O:**  як окремий фактор ризику, щоб не перевантажити матрицю експерименту.

## Основні терміни англійською (2–4 фрази):

1. `backpressure tail latency control`
2. `overload control concurrency limiting`
3. `admission control percentile latency`
4. `thread pool isolation tail latency`
5. `head-of-line blocking scheduler isolation`
6. `adaptive concurrency control microservices`
7. `bounded queue bufferbloat latency`
8. `load shedding overload protection`
9. `user-level threads blocking scheduler`
10. `garbage collection tail latency JVM`

## Синоніми з різних спільнот (SE / ML / Security / HCI):

- **SE / Systems & Runtime (основна спільнота — `cs.SE`, `cs.PF`, `cs.DC`, `cs.PL`):**
  - *Проблема блокування:* `carrier thread pinning`, `thread-pool starvation`, `worker exhaustion`, `event-loop blocking`, `head-of-line (HoL) blocking`, `noisy neighbor / resource contention`, `M:N scheduling bottleneck`, `gray failure` (латентна деградація).
  - *Ізоляція та контроль тиску:* `Bulkhead pattern`, `backpressure`, `admission control`, `flow control`, `concurrency limiting`, `bounded queue / bounded channel`, `throttling`, `rate limiting`, `load shedding`, `graceful degradation`, `thread-pool offloading / dedicated executor`.
  - *Нативна межа та рантайм:* `FFI (Foreign Function Interface)`, `JNI / Panama FFM API`, `native frame / upcall callback`, `lightweight threads / green threads / fibers / coroutines`, `delimited continuations`, `off-heap / unmanaged memory`, `RSS vs Heap`, `GC pause / safepoint latency`, `coordinated omission`.
  - *Оцінювання:* `tail latency (P95/P99/P99.9)`, `goodput`, `saturation boundary`, `SLO / SLI compliance`, `queue depth / in-flight window`.
- **ML / Serving & Heterogeneous Systems (перетин керованого рантайму з нативним C++/GPU кодом):**
  - `model-serving tail latency`, `queueing delay in inference pipelines`, `host-to-native / FFI boundary overhead`, `native kernel blocking`, `runtime lock / thread contention`, `micro-batching / dynamic batching`, `off-heap / VRAM memory pressure`, `workload isolation for CPU/GPU-bound vs I/O-bound tasks`, `adaptive / predictive throttling`.
- **Security / Availability & Resilience (стійкість до вичерпання ресурсів):**
  - `resource-exhaustion DoS`, `slow-native DoS`, `thread-pool exhaustion attack`, `asymmetric resource consumption`, `blast-radius reduction`, `fault containment / isolation boundary`, `resilience under bursty / adversarial traffic`, `native cryptography / TLS blocking overhead`.
- **HCI / User-Perceived Performance (вплив хвостових затримок на користувача):**
  - `user-perceived latency`, `system responsiveness / interactivity`, `time-to-first-byte (TTFB) / time-to-first-response`, `Apdex score` (індекс задоволеності часом відгуку), `main-thread blocking / UI freeze` (концептуальний аналог голодування спільного пулу).

## Метод / техніка:

- **Методологічний підхід:** експериментальна інженерія програмного забезпечення (**Empirical Software Engineering, ESE**) — повний багатофакторний експеримент ($2^5 = 32$ досліди, ітераційні тест-кейси `TC-1`–`TC-5`) у поєднанні з мікробенчмаркінгом (`JMH`) і змішаним навантаженням; з перспективою розширення до **Design Science Research (DSR)** для адаптивного захисту пулу носіїв.
- **Формалізація:** нелінійна, стохастична, дискретна модель «сірого ящика» з розподіленими параметрами (відкрита схема та контур зі зворотним зв'язком між генератором навантаження $f_1$ і пулом носіїв $f_2$), попередня лінійна регресія ($R^2$, ANOVA $F$-критерій) та критерій якості $J(u)$, що збалансовує $P_{99}$ і RSS.
- **Стратегії ізоляції пулу носіїв (об'єкт порівняння):**
  1. стандартне виконання без ізоляції (`ForkJoinPool` за замовчуванням);
  2. семафорне обмеження (**Bulkhead + Backpressure** через `Semaphore` / обмежену чергу з таймаутом перед нативним викликом);
  3. виділений пул платформних потоків (`Executors.newFixedThreadPool`) для FFM/JNI-викликів;
  4. масштабування пулу носіїв (`jdk.virtualThreadScheduler.parallelism` / `maxPoolSize`).
- **Техніки контролю та стратифікації (з урахуванням ПЗ2):** порівняння `JDK 21 LTS + JNI` проти `JDK 25 LTS + Panama FFM` (JEP 491), розмежування блокуючого системного виклику в C та CPU-bound обчислення зі зворотним викликом (`upcall callback`), фіксація/контроль GC (`G1GC` / `ZGC`), закріплення фізичних ядер (`taskset`), вимкнення SMT, JIT warm-up і фазований сценарій (`Warm-up → Nominal → Burst/Slowdown → Recovery`).

## Артефакт / тип системи:

- **Тип досліджуваної системи:** високонавантажені програмні системи на базі **JVM** (`OpenJDK 21 LTS` / `OpenJDK 25 LTS`), що під конкурентним навантаженням одночасно виконують мережевий та файловий I/O у віртуальних потоках (`Project Loom`, `ForkJoinPool`) і прямі/зворотні виклики нативних C/C++ бібліотек через **JNI** та **Panama FFM API**.
- **Вихідний артефакт:**
  1. **Модульний автоматизований тестовий стенд** на Java (Maven) та C/C++ (GCC/Clang, Make) із 5 модулів: керування тестами, генератор змішаного навантаження із захистом ($f_1$), виконавчий пул із C-бібліотекою прямих і зворотних викликів ($f_2$), асинхронний збір вимірів (неблокуюча черга → JSON, JFR, `HdrHistogram`, `pidstat`) та модуль зведення й порівняння результатів (Python/Bash, обчислення $J(u)$).
  2. **Прикладні реалізації патернів ізоляції пулу носіїв** (Bulkhead/Semaphore з backpressure, виділений пул платформних потоків, масштабування пулу носіїв).
  3. **Емпіричні карти межі стійкості планувальника та інженерне дерево рішень** для вибору конфігурації при міграції корпоративних Java-систем із нативним кодом на віртуальні потоки.

## Оцінювання (benchmark, dataset, metric):

- **Benchmark / дизайн експерименту:**
  - Повний факторний експеримент $2^5 = 32$ (пул носіїв `4`/`8` × стек `JDK 21+JNI` / `JDK 25+FFM` × воркери `64`/`96` × `upcall callback` `0`/`+5 мс` × нативне блокування `15`/`30 мс`) у 5 ітераційних класах тест-кейсів (`TC-1` базова лінія I/O → `TC-2` прямий нативний виклик → `TC-3` зворотний виклик → `TC-4` Bulkhead/Semaphore → `TC-5` виділений пул платформних потоків), доповнений мікротестами **JMH** для базових витрат переходу JNI/FFM.
  - **Baselines:** (1) ізольований сокетний і файловий I/O без нативного коду ($P_{99,\mathrm{base}}$, $\mathrm{RSS}_{\mathrm{base}}$); (2) віртуальні потоки без захисту; (3) масштабування пулу носіїв; (4) виділений пул платформних потоків.
  - **Середовище та відтворюваність:** bare-metal Arch Linux (Intel Core i5-10400F, 6 фізичних ядер без SMT, 32 ГБ DDR4; закріплення ядер через `taskset` — 4 під JVM і 2 під генератор/логи, без контейнеризації), фіксована купа `-Xms2G -Xmx8G`, окремий процес JVM на кожен режим, прогрів JIT, серії повторних прогонів (базово $\ge 3 \times 20$~с, $>2000$ оп./ітерацію; за ПЗ2 — розширення до 10–30 повторів і перевірка фази `Burst → Recovery`).
- **Dataset / профілі навантаження:**
  - Синтетичний змішаний трафік: сусідній мережевий сокетний I/O (локальний сервер із керованою затримкою), контрольний файловий I/O (`tmpfs` у пам'яті проти прямого запису `O_DIRECT` на диск) та реальна нативна C/C++-бібліотека через JNI/FFM (блокуюче очікування / системний виклик та CPU-bound обчислення + `upcall` в Java).
- **Метрики та інструменти:**
  - *Продуктивність і затримки:* пропускна здатність (**Throughput / Goodput**, ops/sec), квантилі затримок (**$P_{50}$, $P_{95}$, $P_{99}$, $P_{99.9}$**), кратність зростання затримки (тіки CPU, асинхронний JSON, **`HdrHistogram`** із корекцією Coordinated Omission).
  - *Планувальник і CPU:* частота й тривалість подій закріплення (**JFR `jdk.VirtualThreadPinned`**), профілювання CPU/wall-clock (**`async-profiler`**), перемикання контексту й апаратні лічильники (**`perf`**, `mpstat`).
  - *Пам'ять і GC:* динамічна пам'ять **Heap** і паузи GC (**`-Xlog:gc*`**, JFR, JMX), резидентна й нативна пам'ять (**RSS** через `pidstat`, **Native Memory Tracking / NMT**).
  - *Статистичний аналіз і агрегація:* інтегральний показник якості $J(u)$, вибіркове середнє $\bar{y}$, СКВ $s$, 95% довірчий інтервал (Стьюдент), коефіцієнт варіації $CV$, міжквартильний розмах $\mathrm{IQR}$, $R^2$ та ANOVA $F$-критерій.

## Категорії arXiv (основна + 2–4 суміжні):

- **Основна:** `cs.PF` (*Performance*) — емпіричне оцінювання продуктивності, бенчмаркінг, хвостові затримки ($P_{99}$), пропускна здатність і межа стійкості планувальника.
- **Суміжні:**
  1. `cs.DC` (*Distributed, Parallel, and Cluster Computing*) — конкурентність, багатопотоковість, пули потоків, $M{:}N$-планування (`ForkJoinPool`, віртуальні потоки), backpressure та ізоляція ресурсів.
  2. `cs.PL` (*Programming Languages*) — середовища виконання (JVM / HotSpot, OpenJDK 21–25), нативні інтерфейси (JNI, Panama FFM API), збирачі сміття (GC) та JIT-компіляція.
  3. `cs.SE` (*Software Engineering*) — емпірична інженерія ПЗ (ESE), патерни стійкості й ізоляції (Bulkhead, backpressure) та методологія відтворюваного експериментування.
  4. `cs.OS` (*Operating Systems*) — потоки ОС і перемикання контексту, закріплення ядер (`taskset`), резидентна пам'ять (RSS), сокетний і файловий I/O (`O_DIRECT`, `tmpfs`).

## Часові межі:

2023–2026 
