# Пошуковий словник: віртуальні потоки, FFM і JNI

Нижче наведено словник з 6 груп термінів, 20 пошукових фраз і 10 коротких запитів для DSpace. Конкретних робіт я не наводжу. Я також не перевіряв терміни пошуком у репозитаріях. Словник побудований на моїх знаннях предметної області. В українських репозитаріях магістерських робіт цією темою займаються рідко. Тому дає сенс шукати за ширшими групами: «Java», «багатопотоковість», «продуктивність», «JNI».

## 1. Предметна область

| UA                                      | EN                      | Синоніми                                            | Скорочення | Близькі терміни                               |
| --------------------------------------- | ----------------------- | --------------------------------------------------- | ---------- | --------------------------------------------- |
| Віртуальні потоки                       | virtual threads         | легкі потоки, користувацькі потоки, «зелені» потоки | VT         | Project Loom, fibers, корутини, green threads |
| Потік-носій                             | carrier thread          | базовий потік, потік-перевізник                     | –          | ForkJoinPool, scheduler, mount/unmount        |
| Паралельне та конкурентне програмування | concurrent programming  | багатопотокове програмування, багатопотоковість     | –          | multithreading, асинхронність, reactive       |
| Взаємодія Java з нативним кодом         | Java native interop     | міжмовна взаємодія, інтеграція з C/C++              | –          | foreign function interface, native code       |
| Продуктивність серверних систем         | server-side performance | продуктивність високонавантажених сервісів          | –          | throughput, масштабованість, scalability      |
| Планування потоків                      | thread scheduling       | диспетчеризація, планувальник                       | –          | work stealing, M:N scheduling                 |

## 2. Проблема

| UA                                 | EN                       | Синоніми                                | Скорочення | Близькі терміни                                     |
| ---------------------------------- | ------------------------ | --------------------------------------- | ---------- | --------------------------------------------------- |
| Закріплення потоку-носія           | carrier thread pinning   | pinning, прикріплення, блокування носія | –          | JEP 491, synchronized pinning, native frame pinning |
| Голодування пулу носіїв            | carrier pool starvation  | виснаження пулу, thread starvation      | –          | thread pool exhaustion, scheduler saturation        |
| Деградація хвостових затримок      | tail latency degradation | зростання перцентильної затримки        | P99, P99.9 | latency spikes, jitter, p95                         |
| Блокування I/O                     | blocking I/O             | блокувальні операції вводу-виводу       | –          | socket I/O, file I/O, syscall blocking              |
| Зворотний виклик із нативного коду | native-to-Java upcall    | callback, зворотний виклик              | –          | upcall stub, JNI callback                           |
| Межа стійкості системи             | stability threshold      | поріг стійкості, точка насичення        | –          | saturation point, knee point, capacity limit        |
| Взаємний вплив робочих навантажень | noisy neighbor           | інтерференція, ефект сусіда             | –          | resource contention, head-of-line blocking          |

## 3. Метод

| UA                                | EN                             | Синоніми                               | Скорочення | Близькі терміни                                     |
| --------------------------------- | ------------------------------ | -------------------------------------- | ---------- | --------------------------------------------------- |
| Семафорне обмеження               | semaphore bulkhead             | Bulkhead, перебірки, ізоляція ресурсів | –          | concurrency limit, resilience patterns              |
| Зворотний тиск                    | backpressure                   | контроль потоку, обмеження черги       | –          | rate limiting, load shedding, admission control     |
| Виділений пул платформних потоків | dedicated platform thread pool | окремий пул, ізольований виконавець    | –          | executor isolation, ThreadPoolExecutor              |
| Масштабування пулу носіїв         | carrier pool scaling           | збільшення parallelism                 | –          | jdk.virtualThreadScheduler.parallelism, maxPoolSize |
| Патерн ізоляції                   | isolation pattern              | патерн відмовостійкості                | –          | fault isolation, resilience4j                       |
| Кількісне моделювання             | queueing model                 | теорія черг, модель обслуговування     | M/M/c      | Little's law, utilization                           |
| Факторний експеримент             | factorial design               | планування експерименту                | DoE        | stratified comparison, ablation                     |

## 4. Artifact / тип системи

| UA                                     | EN                        | Синоніми                          | Скорочення | Близькі терміни                        |
| -------------------------------------- | ------------------------- | --------------------------------- | ---------- | -------------------------------------- |
| Високонавантажений сервіс              | high-load service         | висококонкурентний сервер         | –          | microservice, backend                  |
| Мережевий сервер                       | network server            | сокетний сервер                   | –          | TCP server, HTTP server                |
| Тестовий стенд                         | benchmark harness         | експериментальна установка, стенд | –          | testbed, load generator                |
| Бібліотека-обгортка над нативним кодом | native wrapper library    | біндинги                          | –          | binding generator, jextract            |
| Контейнеризоване середовище            | containerized environment | обмежений ресурсний бюджет        | –          | cgroups, CPU limits, Docker            |
| Шаблон проєктування                    | design pattern            | патерн, прикладний патерн         | –          | reference architecture, best practices |

## 5. Technologies

| UA                              | EN                            | Синоніми                | Скорочення | Близькі терміни                                                   |
| ------------------------------- | ----------------------------- | ----------------------- | ---------- | ----------------------------------------------------------------- |
| Java Native Interface           | Java Native Interface         | нативний інтерфейс Java | JNI        | native methods, System.loadLibrary                                |
| API зовнішніх функцій і пам'яті | Foreign Function & Memory API | Panama FFM              | FFM, FFI   | Project Panama, MemorySegment, Linker, Arena, jextract            |
| Віртуальні потоки JDK           | JDK virtual threads           | JEP 444                 | –          | Executors.newVirtualThreadPerTaskExecutor, structured concurrency |
| JDK 21 та JDK 25                | JDK 21 / JDK 25               | LTS-версії              | LTS        | JEP 491, OpenJDK                                                  |
| C/C++                           | C/C++                         | нативні бібліотеки      | –          | shared library, .so, .dll                                         |
| JMH                             | Java Microbenchmark Harness   | мікробенчмаркінг        | JMH        | async-profiler, JFR                                               |
| Netty / Spring                  | Netty / Spring Boot           | веб-фреймворки          | –          | Tomcat, Helidon, Jetty                                            |

## 6. Evaluation / experiment

| UA                         | EN               | Синоніми                     | Скорочення | Близькі терміни                                        |
| -------------------------- | ---------------- | ---------------------------- | ---------- | ------------------------------------------------------ |
| Емпіричне дослідження      | empirical study  | експериментальне дослідження | –          | controlled experiment, replication                     |
| Хвостова затримка          | tail latency     | перцентильна затримка        | P99        | percentile latency, HdrHistogram                       |
| Пропускна здатність        | throughput       | продуктивність               | RPS, TPS   | ops/s, capacity                                        |
| Споживання пам'яті         | memory footprint | витрати пам'яті              | RSS, Heap  | GC, native memory, NMT                                 |
| Навантажувальне тестування | load testing     | стрес-тестування             | –          | wLoad, wrk, Gatling, JMeter, k6                        |
| Профілювання               | profiling        | аналіз продуктивності        | JFR        | flame graph, async-profiler                            |
| Відтворюваність            | reproducibility  | повторюваність               | –          | statistical significance, warm-up, confidence interval |

## 20 пошукових фраз

1. віртуальні потоки Java продуктивність
2. закріплення потоку-носія virtual threads
3. Java Project Loom дослідження
4. Panama FFM API порівняння з JNI
5. взаємодія Java з нативним кодом C/C++
6. JNI виклики накладні витрати
7. Foreign Function and Memory API Java
8. голодування пулу потоків Java
9. хвостова затримка P99 Java-сервіс
10. патерн Bulkhead відмовостійкість мікросервіси
11. зворотний тиск backpressure Java
12. пул платформних потоків ізоляція навантаження
13. JDK 21 JDK 25 порівняння продуктивності
14. JMH бенчмарк багатопотоковість
15. блокувальний ввод-вивід віртуальні потоки
16. планувальник ForkJoinPool віртуальні потоки
17. virtual threads pinning native calls
18. Java virtual threads JNI FFM benchmark
19. carrier thread pool starvation tail latency
20. навантажувальне тестування Java-сервісу затримка пам'ять

## 10 коротких запитів для DSpace

1. віртуальні потоки
2. Project Loom
3. Java JNI
4. Panama FFM
5. carrier thread
6. thread pinning
7. Bulkhead backpressure
8. Java багатопотоковість продуктивність
9. JMH бенчмарк
10. virtual threads Java

## Поради щодо пошуку

- У DSpace поєднуйте терміни через `AND` та `OR`. Наприклад: `("віртуальні потоки" OR "virtual threads") AND Java`.
- Шукайте за полями «назва», «анотація» й «ключові слова».
- Роботи часто пишуть як «Java», «багатопотоковість», «асинхронне програмування» або «високонавантажені системи». Тому починайте з широких запитів і звужуйте їх.
- Перевіряйте також англомовні анотації, бо українські роботи нерідко дублюють їх англійською.
- Репозитарії варто пробувати такі: KPI (ela.kpi.ua), НаУКМА (ekmair.ukma.edu.ua), ЛНУ ім. Франка, ХНУРЕ (openarchive.nure.ua) і ЛП (ena.lpnu.ua). Також корисний агрегатор OpenArchive/BASE. Я не перевіряв їхню наявність і структуру, тож це лише орієнтир.
