---
Date: 2026-12-15
tags:
  - AI
Service: Gemini
Model: gemini-4-neon-medium
Relevance:
Additional:
  - cli
  - abt
Related:
  - "[[Problem Statment]]"
  - "[[Strategy]]"
  - "[[04_RQ & Hypothesis Examiner]]"
  - "[[old Traceability]]"
  - "[[old Method Map]]"
  - "[[08_Department Bridge]]"
  - "[[D02]]"
  - "[[D03]]"
---

# PROMPT

```
TASK
Переклади методологічний апарат англійською у формі, прийнятій
у статтях і research proposal з програмної інженерії:
Problem Statement, Research Objective, Research Questions,
Hypotheses, Research Method, Expected Contributions, Scope and
Limitations.
Збережи терміни з глосарію: [ГЛОСАРІЙ UA–EN].
Окремо вкажи категорії, які не мають прямого відповідника
в англомовній традиції, і як їх передано.
RULES
Не змінюй зміст. Не додавай нових тверджень.
Познач місця, де переклад змушує уточнити оригінал.
```

# RESULT

## Глосарій термінів

Усі наведені нижче терміни вживаються наскрізно в українській та англійській частинах без видозміни.

| Термін УКР (назва) | Термін АНГЛ (назва) | Синоніми, що зустрічалися (укр. та англ.) | Точне значення |
| --- | --- | --- | --- |
| віртуальний потік | virtual thread | легковаговий потік, VT, Project Loom thread | Потік користувацького простору, яким керує планувальник JVM (`M:N`), а не операційна система. |
| потік-носій | carrier thread | носій, платформений потік-носій, OS carrier | Системний (платформений) потік ОС у спільному `ForkJoinPool`, на якому виконуються віртуальні потоки. |
| пул потоків-носіїв | carrier pool | пул носіїв, `ForkJoinPool`, carrier thread pool | Обмежений спільний пул потоків-носіїв JVM, між якими мультиплексуються віртуальні потоки. |
| закріплення потоку-носія | carrier pinning | пінінг, carrier-thread pinning, закріплення носія | Неможливість JVM зняти віртуальний потік із потоку-носія під час блокування (зокрема в нативному кадрі `JNI`/`FFM` або *upcall*). |
| нативна межа (`JNI` / `Panama FFM`) | native boundary (`JNI` / `Panama FFM`) | FFI-межа, нативний бар’єр, JVM ↔ Native boundary | Точка переходу виконання з керованого коду JVM у нативний C/C++ код (включно зі зворотними викликами *upcalls*). |
| хвостова затримка (`P95`, `P99`) | tail latency (`P95`, `P99`) | перцентиль затримки, хвіст розподілу | Верхній квантиль часу відповіді сервісу (95-й або 99-й перцентиль), що визначає поведінку найповільніших запитів. |
| угода про рівень обслуговування (SLO) | service-level objective (SLO) | цільовий рівень якості, цільова межа затримки | Кількісна цільова вимога до якості обслуговування (зокрема верхня межа `P99` для певного класу запитів). |
| корисна пропускна здатність (`Goodput`) | goodput | ефективна пропускна здатність, throughput у межах SLO | Кількість запитів за одиницю часу, оброблених успішно та в межах встановленого SLO (без помилок і відмов). |
| спайкове навантаження | spike workload | спайки, сплески трафіку, bursty workload, bursts | Нестаціонарне навантаження з різким короткочасним зростанням інтенсивності запитів або частки важких операцій. |
| штатний трафік | steady-state workload | нормальний трафік, стаціонарний трафік, nominal load | Стабільне навантаження без сплесків, за якого система працює нижче порогу насичення ресурсів. |
| маскування складом навантаження | composition masking | маскування складом трафіку, aggregated metric blindness | Ефект, за якого глобальний агрегований перцентиль (`P95`/`P99`) приховує критичну деградацію міноритарного класу запитів (`[A82]`). |
| покласова ізоляція | per-class isolation | розділення класів навантаження, class-aware isolation | Відокремлення ресурсних обмежень і моніторингу для різних класів запитів (швидкий мережевий I/O проти важких нативних викликів). |
| зворотний тиск | backpressure | раннє відсіювання, контроль допуску, load shedding, admission control | Кероване обмеження або відхилення надлишкових запитів при перевантаженні для запобігання неконтрольованому росту черг і затримок. |
| подійний алгоритм AIMD | event-driven AIMD | адитивне збільшення та мультиплікативне зменшення, AIMD admission control | Алгоритм адаптивного керування, що плавно збільшує ліміт допуску в стабільному режимі й різко зменшує його при ознаках перевантаження (`[A26]`). |
| конформний запас | conformal margin | конформне калібрування, конформний запас безпеки, conformal prediction bound | Статистично калібрована поправка на невизначеність прогнозу `P99`, яка запобігає передчасному порушенню SLO (`[A35]`). |
| безблокувальна координація | lock-free coordination | lock-free черги, неблокуюча синхронізація | Узгодження доступу потоків через атомарні операції (CAS / `volatile`) без блокуючих замків, із урахуванням кеш-ліній процесора (`[D03]`). |
| голодування нативного класу | native-class starvation | витіснення великих задач, starvation | Стан, за якого пріоритезація швидких запитів майже повністю зупиняє обслуговування важких нативних викликів (`[D02]`). |
| пропорційність відмов ($V_L / V_{zah}$) | rejection-ratio balance ($V_L / V_{zah}$) | квота відмов, метрика балансу відмов | Частка відмов важких (великих) задач відносно загальної кількості відмов у системі, що обмежує їх голодування (`[D02]`). |
| резидентна та нативна пам’ять (`Max RSS`, `NMT`) | resident and native memory (`Max RSS`, `NMT`) | позакупова пам’ять, off-heap memory, нативні стеки | Фізична пам’ять процесу ОС (`Max RSS`) і пам’ять поза купою Java (`Heap`), відстежувана через JVM Native Memory Tracking (`NMT`). |
| фронт Парето | Pareto frontier | Парето-компроміс, Парето-домінування, Pareto-optimal trade-off | Множина конфігурацій, у яких неможливо покращити один критерій (`P99`, `Goodput`, пам’ять) без погіршення іншого. |

---

## ВСТУП

### Актуальність теми та постановка проблеми

Високонавантажені сервери на платформі JVM переходять на віртуальні потоки, щоб обслуговувати тисячі одночасних мережевих I/O-запитів у простому послідовному коді (`[A03, A67, A98]`). Під час звичайного мережевого очікування планувальник JVM знімає віртуальний потік із потоку-носія і передає цей потік-носій іншому запиту.

Цей механізм ламається, коли той самий сервер викликає нативний C/C++ код на нативній межі (`JNI` або `Panama FFM`, включно зі зворотними викликами *upcalls*). Під час нативного виклику виникає закріплення потоку-носія: JVM не може призупинити код ОС. Навіть після `JEP 491` у `JDK 24–25`, який усунув закріплення потоку-носія у блоках `synchronized`, нативна межа (`JNI` / `Panama FFM`) залишається джерелом блокування пулу потоків-носіїв.

Під час спайкового навантаження нативні виклики утримують потоки-носії й вичерпують спільний пул потоків-носіїв. Швидкі мережеві I/O-запити потрапляють у чергу: зростає хвостова затримка (`P99`), збільшується споживання `Heap` та резидентної й нативної пам’яті (`Max RSS`, `NMT`) (`[A108, A66]`), а конкуренція за спільні ресурси запускає лавинне падіння корисної пропускної здатності (`Goodput`) (`[A53, A93, A17]`). Додатково проблему ускладнює маскування складом навантаження (`[A82]`): за малої частки важких запитів (5–6%) єдина глобальна метрика `P95`/`P99` приховує деградацію окремого класу.

Наявні підходи не розв’язують цю задачу для віртуальних потоків на нативній межі (`JNI` / `Panama FFM`):
- предиктивні регулятори пулів (`CloudSafe-TP`, `[A35]`) створено для класичних платформних потоків на `OpenJDK 17` із глобальним `P99`, причому без конформного запасу точкові моделі допускають до 23,76% порушень SLO;
- внутрішньопроцесна ізоляція без скасування (`pBox`, `[A80]`) утримує лише 53,9% пропускної здатності при монополізації ресурсів проти 96% у таргетованого скасування (`Atropos`, `[A53]`), але `[A53]` вимагає ручної розмітки коду;
- клієнтські адаптивні таймаути (`[A17]`) демонструють волатильність при тривалому перевантаженні й потребують серверного зворотного тиску, а подійний алгоритм AIMD (`[A26]`) перевірено лише в симуляції для мережевих вузлів;
- накладні витрати нативної межі (`JNI` / `Panama FFM`, `[A52, A69]`) і деградація віртуальних потоків (`[A108, A66, A67]`) досліджуються окремо -- у проаналізованому академічному корпусі не виявлено праць на перетині віртуальних потоків із нативною межею (`C4 × C5 = 0`) та зі зворотним тиском (`C4 × C7 = 0`), тоді як у суміжному середовищі `Go` ізоляція нативних `CGo`-викликів уже доведена як критична (`[A70]`);
- у локальних магістерських роботах алгоритмічний зворотний тиск погіршував затримки на штатному трафіку (`[M13]`), а реалізація на Java 21 із безблокувальним конвеєром не мала відтворюваного стенда для оцінювання `P99` та пам’яті (`[M11]`).

Для розробників, архітекторів і операторів високонавантажених JVM-сервісів наслідком є порушення SLO за `P99`, падіння `Goodput` і перевитрата `Heap`, `Max RSS` та `NMT` під час спайкового навантаження. **Наукова суперечність:** невідомо, як і за яких умов у межах одного стандартного процесу JVM утримувати `P99` швидких I/O-запитів користувачів у межах SLO за наявності нативних викликів під спайковим навантаженням -- без роздування `Heap` і резидентної та нативної пам’яті (`Max RSS`, `NMT`) через розширення пулу потоків-носіїв і зі збереженням `Goodput` на штатному трафіку.

### Зв’язок з науковими дослідженнями кафедри програмної інженерії

Робота спирається на два дослідження науковців ХНУРЕ, які безпосередньо закривають теоретичну та інженерну основи пропонованого рішення:

1. **Покласове розділення черг і захист від голодування (`[D02]`, Д. І. Гольдінер, О. І. Матвієнко, ХНУРЕ, 2024).**
   - *Чому саме це дослідження:* `[D02]` формалізує багатоканальну систему масового обслуговування $M/M/n/m$ з обмеженою чергою та відмовами при переповненні для неоднорідного потоку вимог різної тривалості -- саме така неоднорідність виникає між швидким I/O і важкими нативними викликами.
   - *Роль у нашій роботі:* з `[D02]` запозичено принцип розбиття потоку на класи за тривалістю обробки, пріоритезацію швидких операцій і метрику пропорційності відмов ($V_L / V_{zah}$), яка не допускає голодування нативного класу.
   - *Як в’яжеться і продовжує напрям:* `[D02]` зупиняється на аналітичній моделі без програмної реалізації та перцентилів `P95`/`P99`; наше дослідження переносить цей механізм у віртуальні потоки JVM (`JDK 21–25`) на нативній межі (`JNI` / `Panama FFM`) з експериментальною перевіркою покласової `P99`, `Goodput` і пам’яті.

2. **Безблокувальна координація під зворотним тиском (`[D03]`, С. Яковлєв, А. Стрельченко, А. Ховрат, В. Кобзєв, ХНУРЕ, `IntSol-2025`).**
   - *Чому саме це дослідження:* `[D03]` доводить, що блокуючі замки під високою конкуренцією підсилюють затримки й варіативність, тоді як оптимізація локальності пам’яті (вирівнювання, *padding* під 64-байтну кеш-лінію) у безблокувальних структурах знижує затримки та стабілізує систему під зворотним тиском.
   - *Роль у нашій роботі:* принципи `[D03]` визначають проєктування гарячого шляху бібліотеки-обгортки (мінімальні власні накладні витрати без блокувань) та вимогу верифікації багатопотокової коректності (тести формату `2:2`).
   - *Як в’яжеться і продовжує напрям:* у висновках `[D03]` прямо сформульовано потребу в *гібридній синхронізації, динамічно адаптивній до змінного рівня конкуренції*; наша робота реалізує цю перспективу на рівні адаптивного регулятора конкурентності для віртуальних потоків JVM.

### Мета, дослідницькі питання, гіпотези та завдання

**Метою роботи** є розроблення та експериментальне оцінювання методу покласової ізоляції й адаптивного керування конкурентністю на нативній межі (`JNI` / `Panama FFM`) і його програмної реалізації у вигляді легкої Java-бібліотеки-обгортки в межах стандартного процесу JVM. Рішення має утримувати `P99` швидких мережевих I/O-запитів у межах SLO під спайковим навантаженням без роздування `Heap`, `Max RSS` і `NMT`, зберігати `Goodput` на штатному трафіку та запобігати голодуванню нативного класу.

**Дослідницькі питання:**
- **RQ1 (діагностичне):** Як змінюються покласова хвостова затримка (`P95`, `P99`) швидких I/O-запитів і споживання `Heap`, `Max RSS` та `NMT` у віртуальних потоках JVM (`JDK 21` проти `JDK 25`) під спайковим навантаженням нативних викликів (`JNI`, `Panama FFM`, *upcalls*), і яка частка деградації зумовлена саме закріпленням потоку-носія порівняно з конкуренцією поза пулом потоків-носіїв (CPU, паузи GC/safepoints, системні блокування ОС) та лагом спостережуваності?
- **RQ2 (конструктивне):** Як спроєктувати в межах одного стандартного процесу JVM метод покласової ізоляції та легкий адаптивний регулятор конкурентності (подійний алгоритм AIMD із конформним запасом, раннім зворотним тиском і безблокувальною координацією), щоб обмежувати нативні виклики під спайковим навантаженням без осциляцій, деградації штатного трафіку та голодування нативного класу?
- **RQ3 (оцінне):** Наскільки розроблений метод і бібліотека-обгортка перевершують чотири базові стратегії (стандартний `ForkJoinPool`, статичний семафорний Bulkhead, виділений `FixedThreadPool`, статично розширений пул потоків-носіїв) за фронтом Парето *(покласова `P99` -- `Goodput` -- `Heap`/`Max RSS`/`NMT`)*, і за яких меж параметрів навантаження (тривалість нативного блокування, частка нативних викликів, тип спайку, `G1GC` проти `ZGC`, `JDK 21` проти `JDK 25`) ця перевага зберігається або зникає?

**Дослідницькі гіпотези:**
- **H1 (`P99` під спайковим навантаженням):** за змішаного спайкового навантаження на `JDK 21` і `JDK 25` застосування бібліотеки-обгортки зменшує покласову `P99` швидких I/O-запитів щонайменше на **20%** (і частку порушень SLO за `P99` щонайменше на **50%**) порівняно зі статичним семафорним Bulkhead, налаштованим під штатний трафік, за утримання пропорційності відмов ($V_L / V_{zah}$) у заданому балансному коридорі. *(Нульова `H0`: різниця відсутня або менша за вказані пороги; пороги обґрунтовані даними `[A35, A17, A80, A53, A82, D02, D03]`.)*
- **H2 (`Goodput` на штатному трафіку):** на штатному трафіку бібліотека-обгортка збільшує `Goodput` щонайменше на **15%** порівняно з консервативним статичним Bulkhead, зберігаючи **≥ 90%** `Goodput` стандартного `ForkJoinPool` при зростанні медіанної затримки не більше ніж на **5%**. *(Нульова `H0`: різниця менша за 15% або `Goodput` нижчий за 90% від базового рівня; `[M13, A53, A26]`.)*
- **H3 (пам’ять `Max RSS` / `NMT`):** за спайкового навантаження нативних викликів бібліотека-обгортка зменшує пікове споживання `Max RSS` і `NMT` щонайменше на **25%** порівняно зі статичним розширенням пулу потоків-носіїв (`maxPoolSize`) за співставної або нижчої покласової `P99` швидких I/O-запитів. *(Нульова `H0`: різниця менша за 25%; `[A108, A66, A35, A14]`.)*

**Завдання дослідження** відображено на шість кроків методології **DSRM (Peffers et al., 2007)**:
1. *Визначення проблеми та цілей рішення (DSRM 1–2, `RQ1`):* систематизувати причини закріплення потоку-носія й маскування складом навантаження; розгорнути апаратно ізольований bare-metal стенд і провести факторну діагностику на `JDK 21` та `JDK 25`, відокремивши внесок закріплення потоку-носія від конкуренції поза пулом і похибок вимірювання.
2. *Проєктування та розробка (DSRM 3, `RQ2`):* спроєктувати метод покласової ізоляції й адаптивного регулювання конкурентності та реалізувати його у вигляді легкої Java-бібліотеки-обгортки для `OpenJDK 21–25` із безблокувальною координацією.
3. *Демонстрація (DSRM 4, `RQ2`):* підтвердити працездатність бібліотеки-обгортки, її низькі власні витрати на критичному шляху та відсутність незгасаючих осциляцій і голодування нативного класу.
4. *Оцінювання (DSRM 5, `RQ3`):* виконати порівняльний контрольований експеримент проти чотирьох базових стратегій, перевірити гіпотези `H1`–`H3`, побудувати фронт Парето та визначити межі застосовності рішення.
5. *Комунікація (DSRM 6):* зафіксувати обмеження за рамкою ABC, оприлюднити відкритий пакет відтворюваності стенда й бібліотеки та апробувати результати.

### Об’єкт і предмет дослідження

**Об’єкт дослідження** -- процес виконання змішаного навантаження (швидкі мережеві I/O-запити та блокувальні нативні виклики `JNI` / `Panama FFM`) у віртуальних потоках JVM (`JDK 21–25`).
**Предмет дослідження** -- методи та механізми покласової ізоляції, адаптивного керування конкурентністю зі зворотним тиском і емпіричного оцінювання покласової хвостової затримки (`P95`, `P99`), `Goodput` та споживання пам’яті (`Heap`, `Max RSS`, `NMT`) у межах стандартного процесу JVM.

### Стратегія та методи дослідження

Дослідження виконується за стратегією **Design Science Research (DSRM, Peffers et al., 2007)** у поєднанні з **лабораторним контрольованим експериментом і бенчмаркінгом** (стандарти ACM SIGSOFT), оскільки робота розв’язує практичну проблему шляхом створення нового складеного артефакту. Альтернативні стратегії відхилено свідомо: *Action Design Research* неможлива без доступу до промислової організації й живого продакшен-трафіку, а суто емпіричне порівняння або окреме симуляційне моделювання не створюють робочої інстанціації в межах 6-місячного бюджету та втрачають точність на рівні JVM і ОС.

- **Для `RQ1` і `RQ3` (DSRM 1–2, 5):** лабораторний контрольований експеримент на апаратно ізольованій фізичній станції (`Intel Core i5-10400F`, 4+2 фізичні ядра без SMT через `cgroups`/`taskset`, `32 GB RAM`, `Arch Linux` без контейнеризації) із `JMH`, `HdrHistogram` (без *coordinated omission*), `JFR`, `NMT`, `perf`/`eBPF` і непараметричною статистикою (15–30 незалежних прогонів, бутстреп-інтервали, критерії Вілкоксона й Крускала–Волліса, розмір ефекту $\hat{A}_{12}$, аналіз фронту Парето).
- **Для `RQ2` (DSRM 3–4):** конструктивне проєктування на основі моделей теорії черг (`[A27, D02]`), подійного алгоритму AIMD (`[A26]`), конформного запасу (`[A35]`), покласового моніторингу (`[A82]`) та безблокувальної координації (`[D03]`), а також мікробенчмаркінг власних накладних витрат через `JMH`.

За рамкою **ABC (Stol, Fitzgerald, 2018)** стратегія свідомо максимізує **точність вимірювання поведінки (B)** на bare-metal стенді, необхідну для чистої декомпозиції закріплення потоку-носія. Водночас ми свідомо обмежуємо **реалістичність виробничого контексту (C)** (синтетичні спайки та адаптовані відкриті патерни замість живого продакшен-трафіку) і частково **узагальнюваність (A)** (одна апаратна платформа без NUMA та контейнерного тротлінгу, лише `OpenJDK 21/25` і `G1GC`/`ZGC`), що прямо фіксується в обмеженнях роботи.

### Наукова новизна одержаних результатів

1. **Вперше запропоновано** метод покласової внутрішньо-JVM ізоляції та адаптивного керування конкурентністю на нативній межі (`JNI` / `Panama FFM`, *upcalls*) для віртуальних потоків (`JDK 21–25`), який поєднує подійний алгоритм AIMD із конформним запасом, раннім зворотним тиском і роздільним моніторингом `P99` швидких I/O-запитів та нативного класу, усуваючи маскування складом навантаження без модифікації JVM чи ОС (у проаналізованому корпусі `2020–2026` років прямих аналогів не виявлено: `C4 × C5 = 0`, `C4 × C7 = 0`).
2. **Удосконалено** механізм адаптивного обмеження конкурентності й безблокувальної координації (у легкій Java-бібліотеці-обгортці), який, розвиваючи ідеї `[D02]` і `[D03]`, на відміну від офлайн-навчених регуляторів і статичних bulkhead-ів утримує пропорційність відмов ($V_L / V_{zah}$) без незгасаючих осциляцій, деградації `Goodput` на штатному трафіку та роздування `Heap`, `Max RSS` і `NMT`.
3. **Набула подальшого розвитку** методика факторної декомпозиції деградації віртуальних потоків JVM (`JDK 21` проти `JDK 25`, `G1GC` проти `ZGC`) на ізольованому bare-metal стенді (`cgroups`/`taskset`, `JFR`, `NMT`, `eBPF`), що кількісно відокремлює внесок закріплення потоку-носія від позапулової конкуренції та оцінює фронт Парето проти чотирьох базових стратегій.

### Практичне значення одержаних результатів

- **Для архітекторів високонавантажених JVM-систем:** кількісна матриця компромісів між п’ятьма стратегіями, карта меж застосовності та відкритий відтворюваний bare-metal стенд для перевірки порогів закріплення потоку-носія перед переходом на `JDK 21–25` і `Panama FFM`.
- **Для розробників Java-фреймворків і нативних SDK-обгорток:** легка Java-бібліотека-обгортка з покласовим зворотним зв’язком і безблокувальною координацією, що працює у стандартній JVM без ручної розмітки скасування (`[A53]`), без важких `ThreadLocal`-буферів (`[A66]`) і без `Arena.ofConfined` у гарячих циклах (`[A52]`).

### Апробація та структура роботи

У межах кроку «Комунікація» DSRM результати планується апробувати на **Міжнародному молодіжному форумі «Радіоелектроніка та молодь у XXI столітті»** (ХНУРЕ) із публікацією тез доповіді, підготувати наукову статтю, оприлюднити відкритий пакет відтворюваності та представити роботу на публічному захисті.

Робота складається зі вступу, чотирьох розділів, висновків, списку джерел і додатків: **розділ 1** -- аналіз предметної області, праць кафедри й дослідницьких прогалин; **розділ 2** -- методика, bare-metal стенд і факторна діагностика (`RQ1`); **розділ 3** -- проєктування методу, реалізація бібліотеки-обгортки та її демонстрація (`RQ2`); **розділ 4** -- порівняльне оцінювання проти чотирьох базових стратегій, перевірка гіпотез `H1`–`H3`, аналіз фронту Парето й обмежень за рамкою ABC (`RQ3`).

---

## Methodological Apparatus (English)

### Problem Statement

High-load JVM servers increasingly adopt **virtual threads** to serve thousands of concurrent network I/O requests using straightforward sequential code (`[A03, A67, A98]`). During ordinary network waits, the JVM scheduler unmounts a virtual thread from its **carrier thread** and reassigns that carrier to another task.

This cooperative model breaks down when the same server invokes native C/C++ libraries across the **native boundary (`JNI` / `Panama FFM`)**, including *upcalls*. While native code executes, **carrier pinning** prevents the JVM from unmounting the virtual thread. Although `JEP 491` in `JDK 24–25` eliminated pinning inside `synchronized` blocks, the native boundary remains an unresolved source of **carrier pool** exhaustion.

Under a **spike workload**, concurrent native calls occupy carrier threads and starve fast network I/O requests. As queues build up, **tail latency (`P99`)** spikes, `Heap` and **resident and native memory (`Max RSS`, `NMT`)** grow (`[A108, A66]`), and resource contention triggers cascading **goodput** collapse (`[A53, A93, A17]`). Furthermore, **composition masking** (`[A82]`) hides degradation of a minority heavy class (5–6% share) behind global `P95`/`P99` aggregates.

Existing mechanisms do not close this gap for virtual threads at the native boundary:
- predictive pool controllers (`CloudSafe-TP`, `[A35]`) target classical platform-thread pools on `OpenJDK 17` using global `P99`, and point-estimate models without a **conformal margin** incur up to 23.76% **SLO** violations;
- in-process isolation without cancellation (`pBox`, `[A80]`) retains only 53.9% throughput under resource monopolization versus 96% for targeted cancellation (`Atropos`, `[A53]`), yet `[A53]` requires manual cancellation annotations;
- client-side adaptive timeouts (`[A17]`) exhibit rate volatility under sustained overload, while **event-driven AIMD** (`[A26]`) was evaluated only in network-node simulations;
- native-boundary overhead (`[A52, A69]`) and virtual-thread degradation (`[A108, A66, A67]`) are studied separately (`C4 × C5 = 0`, `C4 × C7 = 0`), whereas native-call isolation (`CGo`) is already recognized as critical in Go (`[A70]`);
- local theses either incurred extra latency under **steady-state workload** (`[M13]`) or lacked a reproducible benchmark for `P99` and memory (`[M11]`).

Consequently, it remains unknown how and under what conditions a standard JVM process can keep fast I/O `P99` within SLO during native-call spikes without inflating `Heap`, `Max RSS`, and `NMT` through carrier-pool expansion and without degrading goodput under steady-state workload.

### Research Objective

To design, implement, and empirically evaluate a composite artifact--a **per-class isolation** and adaptive concurrency-control method across the **native boundary (`JNI` / `Panama FFM`)** and its lightweight Java wrapper library within a standard JVM process--that maintains fast I/O `P99` within SLO under spike workloads without inflating `Heap`, `Max RSS`, and `NMT`, preserves steady-state goodput, and prevents **native-class starvation**.

### Research Questions

- **RQ1 (Diagnostic / Causal):** How do per-class tail latencies (`P95`, `P99`) of fast socket I/O requests and memory usage (`Heap`, `Max RSS`, `NMT`) change in JVM virtual threads (`JDK 21` vs. `JDK 25`) under spike workloads of native calls (`JNI`, `Panama FFM`, *upcalls*), and what share of this degradation is caused by carrier pinning versus out-of-pool contention (CPU saturation, GC/safepoint pauses, OS locks) and observability lag?
- **RQ2 (Constructive):** How can a per-class isolation method and lightweight adaptive concurrency limiter (combining event-driven AIMD with a conformal margin, early **backpressure**, and **lock-free coordination**) be designed inside a standard JVM process--without modifying the JVM or OS--to bound native calls during spikes without oscillations, steady-state degradation, or native-class starvation?
- **RQ3 (Evaluative / Comparative):** To what extent do the proposed method and wrapper library outperform four baselines (default `ForkJoinPool`, static semaphore bulkhead, dedicated `FixedThreadPool`, and static carrier-pool expansion) along the **Pareto frontier** *(per-class `P99` vs. goodput vs. `Heap`/`Max RSS`/`NMT`)*, and under which workload boundaries (native blocking duration, native call share, spike profile, `G1GC` vs. `ZGC`, `JDK 21` vs. `JDK 25`) does this advantage hold or disappear?

### Hypotheses

- **H1 (`P99` under spikes):** Under mixed spike workloads on `JDK 21` and `JDK 25`, the wrapper library reduces per-class `P99` of fast I/O requests by at least **20%** (and `P99` SLO violations by at least **50%**) compared to a static semaphore bulkhead tuned for steady-state traffic, while keeping the **rejection-ratio balance ($V_L / V_{zah}$)** within a configured non-starvation bound (`[A35, A17, A80, A53, A82, D02, D03]`). *(`H0`: no improvement or smaller than these thresholds.)*
- **H2 (Steady-state goodput):** Under steady-state mixed workloads, the wrapper library increases goodput by at least **15%** compared to a conservative spike-tuned static bulkhead, retaining **≥ 90%** of default `ForkJoinPool` goodput with median latency overhead **≤ 5%** (`[M13, A53, A26]`). *(`H0`: gain < 15% or goodput < 90% of default.)*
- **H3 (Memory efficiency):** Under native-call spikes, the wrapper library reduces peak `Max RSS` and `NMT` by at least **25%** compared to static carrier-pool expansion (`maxPoolSize`) at comparable or lower fast-I/O `P99` (`[A108, A66, A35, A14]`). *(`H0`: reduction < 25%.)*

### Research Method

The study follows **Design Science Research Methodology (DSRM, Peffers et al., 2007)** combined with **laboratory controlled experimentation and benchmarking** (ACM SIGSOFT standards). *Action Design Research* is excluded due to lack of access to an industrial production deployment, while purely observational or simulation-only studies would not deliver a verified JVM artifact within a 6-month budget.

- **Artifact construction (`RQ2`, DSRM 3–4):** builds on finite-queue prioritization and rejection-ratio balance (`[A27, D02]`), event-driven AIMD (`[A26]`), conformal safety margins (`[A35]`), per-class latency monitoring (`[A82]`), and cache-aligned lock-free coordination (`[D03]`), validated for hot-path overhead via `JMH` and `2:2` concurrency correctness tests.
- **Empirical diagnosis and evaluation (`RQ1`, `RQ3`, DSRM 1–2, 5):** runs on a hardware-isolated bare-metal Linux workstation (`Intel Core i5-10400F`, 4+2 physical cores via `cgroups`/`taskset`, SMT disabled, `32 GB RAM`, `Arch Linux`, no containerization) using `OpenJDK 21/25`, `G1GC`/`ZGC`, `JMH`, `HdrHistogram` (corrected for coordinated omission), `JFR`, `NMT`, and `perf`/`eBPF`, with 15–30 independent JVM restarts, bootstrap confidence intervals, Wilcoxon/Kruskal–Wallis tests, Vargha–Delaney $\hat{A}_{12}$, and Pareto dominance analysis.

### Expected Contributions

1. **Method:** A per-class, in-JVM isolation and adaptive concurrency-control method for the native boundary (`JNI` / `Panama FFM`, *upcalls*) in `JDK 21–25` virtual threads that mitigates composition masking without modifying the JVM or OS (`C4 × C5 = 0`, `C4 × C7 = 0`).
2. **Software Artifact:** A lightweight Java wrapper library with lock-free coordination (`[D03]`) and rejection-ratio balancing (`[D02]`) that avoids manual cancellation annotations (`[A53]`), heavy `ThreadLocal` buffers (`[A66]`), and hot-loop `Arena.ofConfined` allocations (`[A52]`).
3. **Reproducible Benchmark and Empirical Evidence:** An open bare-metal testbed and multi-factor dataset quantifying carrier pinning versus out-of-pool contention and establishing the Pareto frontier against four baselines for JVM architects and framework authors.

### Scope and Limitations

Framed by the **ABC framework (Stol, Fitzgerald, 2018)**, the design intentionally maximizes **precision of behavior measurement (B)** via bare-metal isolation at the expense of **context realism (C)** (synthetic spike profiles and open workloads rather than live production traffic or proprietary native libraries) and partial **generalizability (A)** (single x86_64 non-NUMA machine, no container CPU throttling, `OpenJDK 21/25` with `G1GC`/`ZGC` only).

### Категорії української традиції без прямого англомовного відповідника

| Українська категорія | Як передано англійською | Примітка / уточнення |
| --- | --- | --- |
| **Об’єкт і предмет дослідження** | Інтегровано в `Problem Statement`, `Research Objective` та `Scope and Limitations` | В англомовній традиції SE (IEEE TSE / EMSE) окремі рубрики *Object / Subject* не вживаються; їхній зміст передається через контекст системи й досліджувані механізми/метрики. |
| **Наукова новизна («вперше / удосконалено / набуло подальшого розвитку»)** | `Expected Contributions` (з явним розмежуванням методу, програмного артефакту й емпіричної бази) | Трирівнева шкала новизни специфічна для української атестаційної традиції; у міжнародних статтях її замінюють конкретні верифіковані внески (*contributions*). |
| **Апробація результатів** | Відноситься до етапу *Communication* (DSRM 6) і не виноситься в окремий розділ proposal | У західних research proposals публікаційний план подають окремо від методологічного апарату. |
| **Уточнення оригіналу, виявлені під час перекладу** | 1) Уточнено частку важкого класу в `[A82]` (`5–6%` замість `5–10%`); 2) у `[A52, A69]` прибрано непідтверджену згадку криптографії/стиснення; 3) явно додано `RQ1`–`RQ3` і `H1`–`H3` з порогами в українську частину для повної симетрії UA–EN. | Забезпечує 1:1 відповідність українського вступу й англійського `Methodological Apparatus`. |
