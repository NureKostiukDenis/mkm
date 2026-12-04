## Тема

Експериментальне дослідження продуктивності та розробка патернів ізоляції пулу носіїв віртуальних потоків при взаємодії через FFM та JNI під контрольованим навантаженням.

*(EN: Empirical Performance Evaluation and Carrier-Pool Isolation Patterns for Virtual Threads Across the FFM and JNI Boundary Under Controlled Pressure.)*

## Об'єкт

Програмні системи на базі JVM під конкурентним навантаженням, що одночасно виконують нативні виклики (JNI/FFM) та операції мережевого й файлового I/O у віртуальних потоках.

## Предмет

Пропускна здатність (ops/sec), квантилі затримок ($P_{50}$, $P_{95}$, $P_{99}$), витрати динамічної (Heap) і резидентної пам'яті процесу (RSS) та механізми ізоляції пулу носіїв.

## Research Gap

Попри усунення закріплення потоків-носіїв у блоках `synchronized` починаючи з JDK 24 (JEP 491), закріплення на нативних C/C++-фреймах, при зворотних викликах із нативного коду в Java (callbacks) та в окремих операціях файлового I/O збереглося як обмеження JVM.

За результатами аналізу рецензованої літератури 2024–2026 рр. (статус прогалини: **OPEN**), жодна з наявних робіт не поєднує:
1. **Контрольоване, стратифіковане за версіями JVM (JDK 21 проти JDK 25) порівняння** прямих і зворотних викликів JNI та Panama FFM API поруч із мережевим і файловим I/O під навантаженням на обмежений пул носіїв за сталих ресурсних бюджетів.
2. **Кількісну оцінку межі стійкості планувальника** — критичного співвідношення навантаження, розміру пулу носіїв і тривалості нативних викликів, за якого виникає голодування пулу носіїв та різке зростання хвостових затримок ($P_{99}$) сусідніх операцій I/O.
3. **Порівняльну оцінку механізмів захисту пулу носіїв** — застосування механізму зворотного тиску (backpressure / семафорного обмеження Bulkhead), виділеного пулу платформних потоків та масштабування пулу носіїв — за компромісом між затримкою $P_{99}$ та витратами пам'яті (Heap і RSS).

## Термінологія

Українською:

1. Віртуальні потоки JVM та планувальник потоків-носіїв (модель $M{:}N$)
2. Закріплення потоків-носіїв (пінінг носіїв) та голодування пулу носіїв
3. Зворотний тиск (backpressure) та механізми ізоляції пулу носіїв (семафорне обмеження Bulkhead, виділений пул платформних потоків)
4. Нативні виклики та зворотні виклики (JNI та Panama FFM API)
5. Хвостові затримки ($P_{50}$, $P_{95}$, $P_{99}$), пропускна здатність (ops/sec) та витрати пам'яті (Heap, RSS)

Англійською:

1. Java Virtual Threads (Project Loom, $M{:}N$ scheduling)
2. Carrier thread pinning & carrier-pool starvation
3. Backpressure & carrier-pool isolation (Semaphore-guarded Bulkhead, admission control, platform-thread offloading)
4. Native boundary interaction (JNI vs Panama Foreign Function & Memory API, downcalls & callbacks)
5. Tail latency ($P_{50}$, $P_{95}$, $P_{99}$), throughput (ops/sec) & memory footprint (Heap, RSS)

Синоніми:
- **Backpressure:** admission control, concurrency limiting, concurrency throttling, rate limiting, load shedding, bounded bulkhead, adaptive feedback control.
- **Закріплення носіїв:** carrier pinning, thread pinning, residual native pinning, carrier-thread occupation, non-unmountable native frame.
- **Голодування пулу носіїв:** carrier-pool starvation, carrier saturation, scheduler exhaustion, `ForkJoinPool` starvation, cross-workload interference.
- **Зворотні нативні виклики:** native callbacks, upcalls, native-to-Java callbacks, FFM upcall stubs.
- **Віртуальні потоки:** lightweight threads, user-mode threads, fibers, Loom virtual threads.
- **Зміщення вузького місця:** bottleneck relocation, downstream pool exhaustion.

Технологічні терміни:
- OpenJDK 21 LTS, OpenJDK 24/25 LTS, HotSpot JVM, JEP 491, `ForkJoinPool`, `LockSupport.park`.
- JNI (Java Native Interface), Project Panama, Foreign Function & Memory (FFM) API, C/C++ ABI.
- Backpressure-обмежувач (`Semaphore` / Bulkhead), виділений пул платформних потоків (`ThreadPoolExecutor`), масштабування пулу носіїв.
- Події `jdk.VirtualThreadPinned`, JFR (Java Flight Recorder), `async-profiler`, JMH, `HdrHistogram`, `-Xlog:gc*`, `-Xms2G -Xmx8G`.
- Arch Linux, GCC/Clang, Make, Maven, `taskset` (CPU affinity), вимкнення SMT, `tmpfs` проти `O_DIRECT`, `pidstat`, `mpstat`, `perf`, `bpftrace`/`strace`, Python, Bash, JSON.

Методологічні терміни:
- Експериментальна інженерія програмного забезпечення (Empirical Software Engineering, ESE) та розширення до проєктно-орієнтованого дослідження (Design Science Research, DSR).
- Повний багатофакторний експеримент ($2^5 = 32$), ітераційна модель тест-кейсів (TC-1–TC-5), стратифікація за версіями JVM (version stratification).
- Модель «сірого ящика» (відкрита схема та схема зі зворотним зв'язком / adaptive backpressure), інтегральний критерій якості $J(u)$.
- Лінійне регресійне моделювання ($R^2$, дисперсійний аналіз ANOVA), статистична оцінка випадкових похибок (довірчий інтервал Стьюдента, коефіцієнт варіації $CV$, міжквартильний розмах $\mathrm{IQR}$).
- Контроль загроз валідності: Coordinated Omission, прогрів JIT-компілятора та JIT-викривлення мікробенчмарків, сегментний аналіз часових рядів, базові лінії (baselines), умова спростування гіпотези.
