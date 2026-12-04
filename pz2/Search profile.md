## Тема

Експериментальне дослідження продуктивності та розробка патернів ізоляції пулу носіїв віртуальних потоків при взаємодії через FFM та JNI під контрольованим навантаженням.

_(EN: Empirical Performance Evaluation and Carrier-Pool Isolation Patterns for Virtual Threads Across the FFM and JNI Boundary Under Controlled Pressure.)_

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

1. Віртуальні потоки JVM
2. Закріплення потоків-носіїв
3. Зворотний тиск (backpressure)
4. Нативні виклики (JNI та FFM)
5. Операції введення-виведення (I/O)

Англійською:

1. Virtual threads
2. Carrier thread pinning
3. Backpressure
4. Native calls (JNI / FFM)
5. Blocking I/O

Синоніми:

- Virtual threads: lightweight threads, fibers, user-mode threads, corutines
- Carrier thread pinning: thread pinning, carrier-pool starvation
- Backpressure: admission control, concurrency limiting, bulkhead
- Native calls: downcalls, native callbacks (upcalls)
- Blocking I/O: socket I/O, file I/O

Технологічні терміни:

- HotSpot JVM
- OpenJDK 21 / 25
- Project Loom
- `ForkJoinPool`
- JEP 491
- JNI
- Panama FFM API
- `Semaphore` (Bulkhead)
- `ThreadPoolExecutor`
- `jdk.VirtualThreadPinned`
- Socket I/O
- File I/O

Методологічні терміни:

- Empirical Software Engineering (ESE)
- Design Science Research (DSR)
- Повний факторний експеримент ($2^5$)
- Стратифікація за версіями JVM
- Модель «сірого ящика» зі зворотним зв'язком
- Контрольні базові лінії (baselines)
- Регресійне моделювання
- Аналіз загроз валідності
