---
tags:
  - research-log
Related:
  - "[[TE-1]]"
Date: 2026-11-08
---

---

[MB] -- Промпт із завдання
[MB+] -- Промпт із завдання (модифікований)
[ABT] -- Авторський промпт

---

# ПЗ 1

> DATE: 2026-11-08
> Auto-Thinking
> ChatGPT
> [MB]


Визначення тем дослідження у [[mkm/pz1/01_interest/GPT/NP-2|GPT NP-2]]: фокус на Java/Kotlin, багатопоточності, оптимізації та статичному аналізі коду за заданих ресурсних обмежень.

Що взято для ланцюжка:

Перелік проблем у багатопоточності та аналізі програм для порівняння в [[SN-1]] (INPUT A).

Промпт:

```
ROLE
Act as a senior research methodologist, software engineering researcher, and Master's thesis supervisor.

CONTEXT
I am a Master's student in Software Engineering.
I need to define a defensible research topic for my Master's thesis.

MY INTEREST PROFILE
1. What areas interest me?
Java/Kotlin, Python, concurrency, optimization, static program analysis, bug detection

2. What problems do I see?
Nothing

3. What systems have I worked with before?
Android, Web.

4. What data or users are available?
Nothing

5. What type of work am I looking for: theoretical, experimental, engineering, interdisciplinary?
Experimental

6. What topics am I not interested in?
- Comparing GC-s
- Web
- generative AI
- Energy efficiency

7. What are my constraints: time, GPU, API budget, access to respondents, data?
Time: 6 months, 4 hours per day
Free API
My own workstation (i5 10400f + 32gb ram + rtx 3060 12gb)

TASK
Map the current research landscape around my interests.
```

---

> DATE: 2026-11-08
> gemini-4-argon-high
> Gemini
> [MB]


Визначення тем дослідження у [[mkm/pz1/01_interest/Gemini/NP-2|Gemini NP-2]] за тим самим запитом у Gemini.

Що взято для ланцюжка:

Перелік проблем у JVM та паралельному програмуванні для порівняння в [[SN-1]] (INPUT B).

Промпт:

```
ROLE
Act as a senior research methodologist, software engineering researcher, and Master's thesis supervisor.

CONTEXT
I am a Master's student in Software Engineering.
I need to define a defensible research topic for my Master's thesis.

MY INTEREST PROFILE
1. What areas interest me?
Java/Kotlin, Python

2. What problems do I see?
Nothing

3. What systems have I worked with before?
Android, Web

4. What data or users are available?
Nothing

5. What type of work am I looking for: theoretical, experimental, engineering, interdisciplinary?
Experimental

6. What topics am I not interested in?
- Comparing GC-s
- Web
- generative AI
- Energy efficiency

7. What are my constraints: time, GPU, API budget, access to respondents, data?
Time: 6 months, 4 hours per day
Free API
My own workstation (i5 10400f + 32gb ram + rtx 3060 12gb)

TASK
Map the current research landscape around my interests.
```

---

> DATE: 2026-11-10
> antigravity-3.8-flash-high
> Gemini / CLI
> [MB]

Порівняння результатів [[GPT NP-2]] та [[Gemini NP-2]] у [[SN-1]] і виділення 8 спільних проблем.

Що взято для ланцюжка:

Проблема 4: блокування потоків-носіїв (pinning) у віртуальних потоках Java через JNI/FFM та перевитрата пам'яті через ThreadLocal. Передано в [[SK-4]].

Промпт:

```
ROLE
Act as a research synthesis analyst.

INPUT A
[RESULT A]

INPUT B
[RESULT B]

TASK
Compare both analyses.

Create:
1. problems mentioned by both;
2. problems unique to A;
3. problems unique to B;
4. recurring research directions;
5. terminology mismatches;
6. gaps appearing in both;
7. weak/speculative gaps;
8. top 8 problems worth verifying.

For each top problem provide:
- problem statement;
- importance;
- possible gap type;
- keywords;
- Boolean search string;
- evidence needed;
- evidence that would falsify the gap.

Do not invent references.
Do not expose private chain-of-thought.
```

---

> DATE: 2026-11-10
> antigravity-3.8-flash-high
> CLI
> [ABT]

Створення промптів для критичного аналізу кожної з 8 проблем із [[SN-1]].

Що взято для ланцюжка:

Сформовано промпт для перевірки проблеми 4 у [[SK-4]].

Промпт:

```
TASK
Make Skeptical Promprts (Examples: @01_interest/Skeptical/SK-1.md , @01_interest/Skeptical/SK-2.md ) for all blueprints from @01_interest/Synthesis/SN-1.md .

OUTPUT
The same structure as in examples. Mark every file with identifiers as in example. Numeration is dedicated from blueprint num.
```

---

> DATE: 2026-11-10
> antigravity-3.8-flash-high
> Gemini / CLI
> [MB+]

Критичний розбір проблеми 4 у [[SK-4]]: пошук слабких місць та переформулювання теми.

Що взято для ланцюжка:

Формулювання теми з розділу «Цікаве 1»: «Quantifying the Fragility of M:N Runtime Scheduling Under Mixed-Cooperative Execution: An Empirical Study of JVM Carrier-Thread Starvation Induced by Native (FFM/JNI) and Synthetic Blocking». Передано як тему пошуку в [[PX-2]].

Промпт:

```
ROLE
Act as a skeptical senior reviewer from a top-tier software engineering venue.

INPUT
- **Problem Statement:** Following JDK 24's elimination of monitor pinning inside `synchronized` blocks (JEP 491), production JVM systems adopting Virtual Threads (Java 24/25) face uncharacterized performance pathologies: residual carrier-thread pinning in native JNI/FFM frames, class initializers, and local I/O; and severe heap allocation bloat caused by legacy `ThreadLocal` caching instead of JEP 506 `ScopedValue`.
- **Importance:** Developers migrating high-throughput services to Virtual Threads expecting uniform scalability can encounter severe throughput collapses, carrier-thread starvation, and OutOfMemoryErrors due to residual pinning and unthrottled `ThreadLocal` allocations.
- **Possible Gap Type:** Empirical runtime characterization gap & Static detector gap.

TASK
Try to show why each supposed gap may be invalid, trivial, already solved, too broad, too narrow, or merely engineering.

For each:
1. hidden assumptions;
2. alternative terminology;
3. adjacent communities;
4. evidence that would disprove novelty;
5. classify: scientific problem / engineering problem / product feature / educational intervention / methodological issue;
6. stronger formulation.

OUTPUT
Candidate gap | Why it may be false | What to search | What would falsify it | Stronger formulation

RULES
Do not invent references.
Mark memory-based suggestions UNVERIFIED.
```

---

> DATE: 2026-11-10
> Auto
> Perplexity
> [MB]

Пошук наукових робіт 2024–2026 років у [[PX-2]] за сформульованою темою блокування віртуальних потоків.

Що взято для ланцюжка:

Два факти з розділу «Explicit Gaps»:

1. Систематичних оглядів щодо вразливості віртуальних потоків JVM немає.
2. Немає експериментальних порівнянь блокування носіїв між JNI, FFM, сокетами та файлами.
   Обидва пункти передано в запит для [[CT-3]].

Промпт:

```
Act as an academic literature analyst.

RESEARCH AREA
Quantifying the Fragility of M:N Runtime Scheduling Under Mixed-Cooperative Execution: An Empirical Study of JVM Carrier-Thread Starvation Induced by Native (FFM/JNI) and Synthetic Blocking.
* **Automated Software Testing & Verification (ISSTA, ICSE, ASE):** Static bug finders, linting infrastructure (Error Prone, SpotBugs, SonarQube).
* **Compiler Construction (CGO, CC):** Call-graph construction in the presence of dynamic class loading and native boundaries.
SEARCH PERIOD
Prioritize 2024–2026.

SEARCH PRIORITY
1. systematic literature reviews;
2. systematic mapping studies;
3. scoping reviews;
4. meta-analyses;
5. high-quality empirical studies after the newest review.

Search using:
("[TERM A]" OR "[TERM B]")
AND
("[TERM C]" OR "[TERM D]")
AND
("systematic review" OR "systematic literature review" OR "mapping study" OR "scoping review" OR "meta-analysis")

For every source provide:
- exact title;
- authors;
- year;
- venue;
- DOI;
- direct link;
- study type;
- research questions;
- method;
- metrics;
- key findings;
- explicit/inferred gap;
- boundaries/limitations.

OUTPUT
Structured summary followed by:
A. Direct answers to RQs
B. Verified state of the art
C. Confirmed claims with citations
D. Explicit gaps with citations
E. Methodological recommendations

RULES
If a source cannot be found, state NOT RETRIEVED.
Do not invent citations.
```

---

> DATE: 2026-11-10
> Auto
> Perplexity
> [MB]

Пошук суперечностей у літературі щодо віртуальних потоків та перевірка виявлених прогалин у [[CT-3]].

Що взято для ланцюжка:

1. Оцінка стану досліджень FFM/JNI: доказів недостатньо (D — insufficient evidence).
2. Вимоги до експерименту з розділу «What the gap requires»: порівняння версій JVM, JNI та FFM, зворотних викликів, файлів, сокетів, сліпу, кількості носіїв, конкурентності та часу блокування. Текст передано в [[GP-3]].

Промпт:

```
Search scholarly literature from 2024–2026 concerning:
**No direct systematic review exists for JVM virtual-thread fragility.** The only “Virtual Threads” systematic review retrieved concerns VR/AR/MR adoption in fashion design, not Java concurrency.[[dl.acm](https://dl.acm.org/doi/10.1145/3643834.3661575)][[dblp.uni-trier](https://dblp.uni-trier.de/pid/216/0024.html)]

**The FFM/JNI boundary is underexplored experimentally.** Although native frames are identified as a remaining pinning source, the retrieved evidence does not compare JNI, Panama/FFM, file I/O, socket I/O, and synthetic sleep/blocking under controlled carrier-pool pressure.

Determine whether literature shows:
A. broad agreement;
B. conditional agreement;
C. contradictory evidence;
D. insufficient evidence.

Find:
- positive effects;
- negative effects;
- null effects;
- context-dependent effects.

For each study:
Study | Context | Sample | Method | Metric | Effect | Finding | Limitations | DOI/link

Then create:
SUPPORTING cluster
CONTRADICTING cluster
NULL/UNCERTAIN cluster

Consider population, model, dataset, task, metric, design, duration, statistical power.

Finish:
"The contradictory-evidence gap can/cannot currently be defended because..."
```

---

> DATE: 2026-11-11
> Auto
> Perplexity
> [MB+]

Аналіз обмежень у знайдених публікаціях (Pandita 2024, ECMS 2025 та ін.) у [[GP-3]].

Що взято для ланцюжка:

Висновок, що наявні роботи не порівнюють нативні виклики під навантаженням пулу носіїв. Формулювання передано для контрольної перевірки в [[SGP-3]].

Промпт:

```
Analyze recent scholarly sources about:
**The FFM/JNI boundary is underexplored experimentally.** Although native frames are identified as a remaining pinning source, the retrieved evidence does not compare JNI, Panama/FFM, file I/O, socket I/O, and synthetic sleep/blocking under controlled carrier-pool pressure. A decisive study should vary **JVM version, JNI versus FFM, native callbacks, file/socket operations, synthetic blocking, carrier parallelism, concurrency, and blocking duration**, while holding task semantics and resource budgets constant. Version stratification is particularly important because monitor-pinning behavior changed, whereas native-callback pinning remains a distinct concern in the retrieved engineering evidence.

Focus on:
- limitations;
- threats to validity;
- future work;
- open challenges;
- unanswered questions;
- conflicting findings;
- missing populations;
- missing datasets;
- missing benchmarks;
- methodological weaknesses.

OUTPUT
Source | Limitation | Future work | Gap type | Explicit/Infered | Evidence strength | Potential Master's direction
```

---

> DATE: 2026-11-11
> Auto
> Perplexity
> [MB+]

Пошук робіт 2025–2026 років (ACM TACO, SAC, ASPLOS, OOPSLA) у [[SGP-3]], щоб перевірити, чи закрита ця проблема.

Що взято для ланцюжка:

Підтверджено статус: OPEN (проблема відкрита). Роботи 2025–2026 років покращують методику тестування, але не порівнюють FFM і JNI під навантаженням пулу носіїв. Результат передано в [[GEC-3]].

Промпт:

```
A review or earlier study suggests:
**The FFM/JNI boundary is underexplored experimentally.** Although native frames are identified as a remaining pinning source, the retrieved evidence does not compare JNI, Panama/FFM, file I/O, socket I/O, and synthetic sleep/blocking under controlled carrier-pool pressure. A decisive study should vary **JVM version, JNI versus FFM, native callbacks, file/socket operations, synthetic blocking, carrier parallelism, concurrency, and blocking duration**, while holding task semantics and resource budgets constant. Version stratification is particularly important because monitor-pinning behavior changed, whereas native-callback pinning remains a distinct concern in the retrieved engineering evidence.

Search for later peer-reviewed work, especially 2025–2026, that may already address it.

For every later study:
- what part it addresses;
- what remains unresolved;
- classify:
OPEN
PARTIALLY CLOSED
SUBSTANTIALLY CLOSED
REFORMULATED

Final assessment:
"Current status of the gap: ..."
```

---

> DATE: 2026-11-11
> gemini-3.8-flash-high
> Gemini / CLI
> [ABT]

Виділення та перевірка джерел із ланцюжка [[SGP-3]] для створення карток джерел у 04_sources/. Аналогічні дії виконано для [[GP-1]] та [[GP-2]].

Що взято для ланцюжка:

Створено картки перевірених джерел (Src-1 ... Src-23), на які спирається опис проблеми.

Промпт:

```
ЗАДАЧА
Виділи ключові джерела для ланцюжка дослідження @[05_gaps/SGP-3.md] .
Проаналізуй чому це джерело з'явилося в ланцюжку, та виділи ключові моменти.
Проаналізуй abstract, якщо можливо.
Виділи його обмження та можливий геп.
Дай відповідь на питання: "Чи відповідає наведені обмження та гепу в джерелі, тому що написано в аналізі?"


РЕЗУЛЬТАТ
Виділи із кожного: рік, посилання на doi якщо існує (якщо ні, залиш пустим), посилання, рік публікації, авторів списком, тип
дослідження, чи відповідає джерело дійсності: VERIFIED, CORRUPTED, NOT.
Створи для кожного унікального джерела файл за прикладом @04_sources/SrcGP-1.md . Назва файлу це загальний наскрізний індефікатор
Src-[1...N]
```

---

> DATE: 2026-11-11
> gemini-3.8-flash-high
> Gemini / CLI
> [ABT]

Заповнення картки прогалини в дослідженні [[GEC-3]] на основі [[GP-3]] та [[SGP-3]].

Що взято для ланцюжка:

Опис причин блокування потоків через C ABI, збереження проблеми в Panama FFM та перелік 8 параметрів експерименту. Передано в [[TE-1]].

Промпт:

```
ЗАДАЧА
Для @[05_gaps/GP-3.md] та @[05_gaps/SGP-3.md] проаналізуй та заповни за шаблном @[05_gaps/GEC-3.md] .

РЕЗУЛЬТАТ
Заповнений файл @[05_gaps/GEC-3.md]
```

Шаблон `GEC-3`

```
---
Date: 2026-11-11
tags:
  - AI
Service: Gemini
Model: gemini-3.8-flash-high
Additional:
  - cli
Related:
  - "[[GP-3]]"
  - "[[SGP-3]]"
Confidence: LOW/MEDIUM/HIGH
Type:
Title:
---
# Контекст

# Що відомо

# Що невідомо

# Чому важливо

# Доказ 1

# Доказ 2

# Доказ 3

# Яке дослідження може закрити gap

# Що спростує gap
```

---

> DATE: 2026-11-11
> gemini-4-argon-high
> Gemini
> [MB]

Генерація трьох варіантів магістерської теми у [[TE-1]]: теоретичного (A), прикладного (B) та міждисциплінарного (C) з урахуванням обмежень на час і комп'ютер.

Що взято для ланцюжка:

Структура і опис трьох тем передано для оформлення окремих файлів [[T-1]], [[T-2]], [[T-3]].

Промпт:

```
ROLE
Act as a Master's thesis research design advisor.

INPUT
Research problems:
The FFM/JNI boundary is underexplored experimentally.

Verified gaps:
Although native frames are identified as a remaining pinning source, the retrieved evidence does not compare JNI, Panama/FFM, file I/O, socket I/O, and synthetic sleep/blocking under controlled carrier-pool pressure.

Evidence:
A decisive study should vary **JVM version, JNI versus FFM, native callbacks, file/socket operations, synthetic blocking, carrier parallelism, concurrency, and blocking duration**, while holding task semantics and resource budgets constant. Version stratification is particularly important because monitor-pinning behavior changed, whereas native-callback pinning remains a distinct concern in the retrieved engineering evidence.

Constraints:
time: 6 month, 4 hour per day
compute: i5 10400f + 32gb Ram
API: free

TASK
Create exactly three substantially different thesis candidates.

Candidate A:
Deep-theoretical / analytical.

Candidate B:
Applied / engineering.

Candidate C:
Interdisciplinary / frontier.

For each provide:
1. Ukrainian title;
2. English title;
3. Research problem;
4. Verified gap;
5. Object;
6. Subject;
7. RQ (Research Questions);
8. Hypothesis;
9. Aim;
10. Tasks;
15. Anticipated novelty;
16. Practical value;
17. Methodology;
18. Data;
19. Baseline;
20. Metrics;
21. Minimum viable research (MVR);
22. Stretch goal;
23. Compute/resources;
24. Risks;
25. Threats to validity;
22. Key evidence;
23. What could falsify novelty;
24. Feasibility (0–100).
```

---

> DATE: 2026-11-11
> gemini-3.8-flash-high
> Gemini / CLI
> [MB]

Оформлення трьох тем за шаблоном на 30 пунктів в окремі файли: [[T-1]] (теоретична), [[T-2]] (інженерна) та [[T-3]] (міждисциплінарна).

Що взято для ланцюжка:

Сформовані файли тем для вибору напряму дослідження.

Промпт:

```
ЗАДАЧА
Витягни 3 теми із @06_topics/TE-1.md
Стоври для кожної файл за шаблоном @06_topics/T-1.md
Дай відповіді на навдеенні пункти в новому файлі для теми

ПУНКТИ
1. Working title UA
2. Working title EN
3. Research field
4. Research problem
5. Problem evidence
6. Research gap
7. Gap type
8. Object
9. Subject
10. RQ
11. Hypothesis
12. Aim
13. Tasks
14. Novelty
15. Practical contribution
16. Method
17. Dataset/sample
18. Baseline
19. Metrics
20. Tools
21. Compute
22. Ethical risks
23. Threats to validity
24. Minimum viable research
25. Stretch goal
26. Key verified sources
27. Gap evidence
28. Falsification condition
29. Why suitable for Master's thesis
30. Main reason NOT to choose it

РЕЗУЛЬТАТ
3 нових файла із заповниними пунктами
```

---

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Перенесення результатів зовнішнього рецензування (peer review) із CSV-файлів у `07_peer_review/` до відповідних підрозділів звіту `report/body.tex`.

Що взято для ланцюжка:

Оцінки, аргументи «за» і «проти», фактори сумніву від 4 рецензентів для тем A, B і C, а також зведену таблицю підсумкових рекомендацій (3 із 4 голосів за Тему B), додані до розділу `Peer review` у `report/body.tex`.

Промпт:

```
ЗАДАЧА
Перенеси відгуки до тем із csv файлів в відпвідіні праграфи.
Де
- Topic A - @[07_peer_review/First topic.csv]
- Topic B - @07_peer_review/Second topic.csv
- Topic C - @[07_peer_review/Third topic.csv]
- Result - @[07_peer_review/Result.csv]

РЕЗУЛЬТАТ
Перенесені всі відгуки до тем до відповідних параграфів в @[report/body.tex] :
- \subsection{Відгуки щодо теми A}
- \subsection{Відгуки щодо теми B}
- \subsection{Відгуки щодо теми C}
```

---

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Звірка та узгодження основних аспектів звіту `report/body.tex` із файлом `evshi_izd.tex` як джерелом правди. Звіт `evshi_izd.tex` погоджено з викладачем іншої дисципліни: у ньому остаточно визначено методологію поточного етапу (ESE — експериментальна інженерія програмного забезпечення) та можливість подальшого розширення цього дослідження до DSR (проєктно-орієнтованого дослідження з розробкою адаптивного захисту пулу носіїв).

Що взято для ланцюжка:

Усунено розходження у формулюваннях об'єкта, предмета, RQ, гіпотези та завдань Теми B, виправлено DOI для `[Src-24]`, уточнено апаратно-програмну конфігурацію стенда (вимкнене SMT, Arch Linux, без контейнеризації, Maven, матриця 2^5 = 32 та ітерації TC-1–TC-5), а також узгоджено методологічний статус (ESE з перспективою розширення до DSR) у `report/body.tex`.

Промпт:

```
ЗАДАЧА
Проаналізуй @[report/body.tex] на основні аспекти роботи та дослідження.
Знайди невідповідності із вмістом @[evshi_izd.tex] . Визнач основі розходження у двох файлах. Роби акцкцент на @[evshi_izd.tex] як джерело правди.

РЕЗУЛЬТАТ
Внеси зміни та прибери неточності на основі @[evshi_izd.tex] у звіті @[report/body.tex]
```

---

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Написання підсумкового висновку проведеного дослідження у `report/conclusion.tex` простою та зрозумілою мовою без надмірної термінології.

Що взято для ланцюжка:

Сформовано фінальний розділ «Висновок» у `report/conclusion.tex` із підсумками аналізу проблеми, відбору прогалини GEC-3, результатів рецензування та матриці прийняття рішень на користь Теми B.

Промпт:

```
На оснвоі проведеного дослідження напиши висновок у @[report/conclusion.tex] . Пиши простою мовою, уникай велкої термінології використовуючи прості пояснення термінам.
```

---

# ПЗ 2

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Заповнення пошукового профілю `pz2/Search profile.md` (тема, об'єкт, предмет, дослідницький геп та термінологія з акцентом на backpressure) на основі погодженого звіту `pz1/evshi_izd.tex` і карток прогалин [[GP-3]] та [[SGP-3]].

Що взято для ланцюжка:

Сформовано базовий пошуковий профіль у `pz2/Search profile.md` для подальшого пошуку споріднених робіт і побудови пошукового словника.

Промпт:

```
ЗАДАЧА
На основі @[pz1/evshi_izd.tex] заповни @[pz2/Search profile.md] :
- Тема
- Об'єкт
- Предмет
- Дослідницький геп (@[pz1/05_gaps/GP-3.md] @[pz1/05_gaps/SGP-3.md] як додаткова інформація)
- Термінологія за наданим шаблоном, обери найважиливіше та додай Backpressure як оснвоний механізм.

Копіюй інформацію неспотворюючи її.

РЕЗУЛЬТАТ
Заповнений відповідно до шаблону @[pz2/Search profile.md]
```

---

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Уточнення та атомізація розділу термінології у `pz2/Search profile.md`: вилучення сторонніх інструментів і прив'язка виключно до об'єкта дослідження з обмеженням до 5 термінів у базових групах.

Що взято для ланцюжка:

Очищений атомарний набір термінів у `pz2/Search profile.md` (по 5 термінів українською, англійською та серед синонімів, а також окремі списки технологічних і методологічних термінів).

Промпт:

```
ЗАДАЧА
Перепиши термінологію більш атомарно. Термінологія повинна стосуватися виключно об'єкту дослідження. Видали непов'язану із об'єктом інформацію.
Кількість термінів <=5 для "Українською:", "Англійською:", "Синоніми:". для іншого довільна кількість.

РЕЗУЛЬТАТ
Відредагований @pz2/Search profile.md .
```

---

> DATE: 2026-12-05
> Auto
> Perplexity
> [MB]

Побудова розширеного пошукового словника (6 груп термінів, 20 пошукових фраз і 10 запитів для DSpace) для пошуку споріднених магістерських робіт в українських університетських репозитаріях у [[Terminology|pz2/0_perplexity_llm/Terminology.md]].

Що взято для ланцюжка:

Структурований пошуковий словник, набір пошукових фраз і коротких запитів для DSpace у `pz2/0_perplexity_llm/Terminology.md` для систематичного пошуку споріднених кваліфікаційних робіт.

Промпт:

```
ROLE
Виступай як науковий бібліограф і дослідник у галузі інженерії програмного забезпечення.

МОЯ ТЕМА
Експериментальне дослідження продуктивності та розробка патернів ізоляції пулу носіїв віртуальних потоків при взаємодії через FFM та JNI під контрольованим навантаженням.

(EN: Empirical Performance Evaluation and Carrier-Pool Isolation Patterns for Virtual Threads Across the FFM and JNI Boundary Under Controlled Pressure.)

RESEARCH PROBLEM
При переведенні високонавантажених сервісів на віртуальні потоки та заміні традиційного JNI на Panama FFM API виникає проблема неконтрольованого закріплення потоків-носіїв (carrier pinning). Нативні виклики та зворотні виклики (callbacks) блокують спільні потоки процесора, що призводить до деградації сусідніх операцій вводу-виводу (сокетних і файлових), які виконуються на тому ж пулі носіїв. При цьому відсутні систематичні емпіричні дані щодо меж стійкості такої системи та ефективності прикладних патернів ізоляції ресурсів.

RESEARCH GAP
Попри усунення закріплення потоків-носіїв у блоках `synchronized` починаючи з JDK 24 (JEP 491), закріплення на нативних C/C++-фреймах, при зворотних викликах із нативного коду в Java (callbacks) та в окремих операціях файлового I/O збереглося як обмеження JVM.

За результатами аналізу рецензованої літератури 2024–2026 рр. (статус прогалини: **OPEN**), жодна з наявних робіт не поєднує:

1. **Контрольоване, стратифіковане за версіями JVM (JDK 21 проти JDK 25) порівняння** прямих і зворотних викликів JNI та Panama FFM API поруч із мережевим і файловим I/O під навантаженням на обмежений пул носіїв за сталих ресурсних бюджетів.
2. **Кількісну оцінку межі стійкості планувальника** — критичного співвідношення навантаження, розміру пулу носіїв і тривалості нативних викликів, за якого виникає голодування пулу носіїв та різке зростання хвостових затримок ($P_{99}$) сусідніх операцій I/O.
3. **Порівняльну оцінку механізмів захисту пулу носіїв** — застосування механізму зворотного тиску (backpressure / семафорного обмеження Bulkhead), виділеного пулу платформних потоків та масштабування пулу носіїв — за компромісом між затримкою $P_{99}$ та витратами пам'яті (Heap і RSS).


TASK
Сформуй пошуковий словник для знаходження споріднених магістерських робіт в українських університетських репозитаріях.

Побудуй 6 груп термінів:
1. предметна область;
2. проблема;
3. метод;
4. artifact / тип системи;
5. technologies;
6. evaluation / experiment.

Для кожного терміна дай:
- український варіант;
- англійський варіант;
- синоніми;
- скорочення;
- близькі терміни.

Додатково:
- 20 пошукових фраз;
- 10 коротких запитів для відкритого архіву DSpace;

Не вигадуй конкретні роботи.
```

---

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Розробка розширеного переліку пошукових запитів у синтаксисі Solr (32 запити українською та англійською мовами) у [[mkm/pz2/01_student_works/head|pz2/01_student_works/head.md]] на основі [[Terminology|pz2/0_perplexity_llm/Terminology.md]] та `pz2/Search profile.md`.

Що взято для ланцюжка:

За результатами виконання запитів у чотирьох репозитаріях (ELAr, ELAKPI, eKMAIR, EIR NUOS) зібрано 13 валідних студентських кваліфікаційних робіт (`M1`–`M13`) у `pz2/01_student_works/` для подальшого аналізу релевантності.

Промпт:

```
ЗАДАЧА
На основі наведеного прикладу створення пошукових запитів у @[pz2/01_student_works/head.md] , розроби перелік нових запитів на основі
@[pz2/0_perplexity_llm/Terminology.md] та @[pz2/Search profile.md] .
Правила створення пошуквого запиту:
- синтаксис Solr
- синоніми повинні бути перераховані в дужках через OR
- кожний запит повенен бути атомарний та захвачувти великий обсяг робіт
- дублюй український запит англійським як окремі
Слідуй настановам щодо створення зщапитів у @[pz2/0_perplexity_llm/Terminology.md] .

РЕЗУЛЬТАТ
Доповнена таблиця у @[pz2/01_student_works/head.md] лише запитами : `Запит` | Результат .
```

---

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Оцінка релевантності 13 знайдених студентських робіт (`M1`–`M13`) у `pz2/01_student_works/` відносно об'єкта, предмета та Research Gap дослідження у `pz2/report.md`.

Що взято для ланцюжка:

Прямого перекриття Research Gap не виявлено (статус прогалини залишається OPEN). Найближчими за ідеями визначено `M7` (8/10 — ізоляція блокувальних задач у worker threads і P95/P99 на Node.js), `M13` (7/10 — backpressure, P95/P99 і метрики JVM для MQTT/IoT) та `M12` (6/10 — корутини, backpressure і семафори в C#). Відібраний корпус робіт передано для поглибленого розбору в Notebook LLM ([[01_Analysis|pz2/02_notebok_llm/01_Analysis.md]]).

Промпт:

```
ЗАДАЧА
На основі джерел в @[pz2/01_student_works]  розроби висновки щодо ревлентності роботи до теми:
## Об'єкт

Програмні системи на базі JVM під конкурентним навантаженням, що одночасно виконують нативні виклики (JNI/FFM) та операції мережевого й
файлового I/O у віртуальних потоках.

## Предмет

Пропускна здатність (ops/sec), квантилі затримок ($P_{50}$, $P_{95}$, $P_{99}$), витрати динамічної (Heap) і резидентної пам'яті
процесу (RSS) та механізми ізоляції пулу носіїв.

## Research Gap

Попри усунення закріплення потоків-носіїв у блоках `synchronized` починаючи з JDK 24 (JEP 491), закріплення на нативних C/C++-фреймах,
при зворотних викликах із нативного коду в Java (callbacks) та в окремих операціях файлового I/O збереглося як обмеження JVM.

За результатами аналізу рецензованої літератури 2024–2026 рр. (статус прогалини: **OPEN**), жодна з наявних робіт не поєднує:

1. **Контрольоване, стратифіковане за версіями JVM (JDK 21 проти JDK 25) порівняння** прямих і зворотних викликів JNI та Panama FFM API
поруч із мережевим і файловим I/O під навантаженням на обмежений пул носіїв за сталих ресурсних бюджетів.
2. **Кількісну оцінку межі стійкості планувальника** — критичного співвідношення навантаження, розміру пулу носіїв і тривалості
нативних викликів, за якого виникає голодування пулу носіїв та різке зростання хвостових затримок ($P_{99}$) сусідніх операцій I/O.
3. **Порівняльну оцінку механізмів захисту пулу носіїв** — застосування механізму зворотного тиску (backpressure / семафорного
обмеження Bulkhead), виділеного пулу платформних потоків та масштабування пулу носіїв — за компромісом між затримкою $P_{99}$ та
витратами пам'яті (Heap і RSS).

Дай оцінку ревелантності від 0 до 10, 0 -- взагалі про інше, 10 -- є деякі ідейні перетини.

РЕЗУЛЬТАТ
@pz/report.md запиши таблицю:
тег M*|назва роботи|ключова тема в одному реченні|оцінка ревелантності|автор|рік
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Зведена таблиця по 10 магістерських роботах корпусу (`M1`, `M2`, `M4`, `M6`, `M7`, `M8`, `M9`, `M11`, `M12`, `M13`) за метаданими, стеком, експериментами та результатами у [[01_Analysis|pz2/02_notebok_llm/01_Analysis.md]].

Що взято для ланцюжка:

- Сформовано чисту базу фактів по 10 магістерських роботах (бакалаврську `M5` виключено), із яких 5 працюють на JVM (`M1`, `M6`, `M9`, `M11`, `M13`).
- Основні результати корпусу: реактивна модель економить потоки й пам'ять, але синхронна на 15% швидша (`M1`); автономний агент із робастною статистикою MAD знизив MTTR на 83,6–95,1% (`M2`); черги й воркери зняли блокування Event Loop (`M7`); потоки в одній JVM значно ефективніші за окремі JVM-контейнери (`M9`); потоковий стрімінг миттєво віддає перший байт і тримає 1 об'єкт замість 746 МБ (`M12`); адаптивний `backpressure` на ZIO зменшив середню затримку на ~29% і максимальну на ~46% (`M13`).
- Зведені дані передано для побудови карти проблем у [[02_Problem Map|pz2/02_notebok_llm/02_Problem Map.md]].

Промпт:

```
Проаналізуй усі завантажені джерела.

Для кожної магістерської роботи сформуй один рядок:

ID | Назва | Автор | Рік | Університет | Спеціальність | Основна проблема | Мета | Об’єкт | Предмет | Основний метод | Artifact / прототип | Ключові технології | Тип експерименту | Дані / вибірка | Метрики | Основний результат

RULES:

- не вигадуй відсутні дані;
- якщо не знайдено — «не виявлено»;
- для кожного рядка використовуй citation/source reference;
- не змішуй інформацію між роботами.
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Нормалізація та групування проблем 10 магістерських робіт у 10 кластерів із таблицею частотності й виділенням недосліджених зон у [[02_Problem Map|pz2/02_notebok_llm/02_Problem Map.md]].

Що взято для ланцюжка:

- У корпусі домінують 4 кластери проблем (по 4 з 10 робіт, 40% кожен): блокування потоків і вичерпання пулів (`M1, M7, M11, M12`), переповнення черг і брак `backpressure` (`M6, M7, M12, M13`), сліпі зони середніх метрик і «сірі відмови» (`M2, M7, M12, M13`), а також витрати пам'яті та паузи GC (`M1, M4, M9, M12`).
- Добре вивчено: перехід до асинхронно-реактивних моделей, зовнішні брокери/черги та перехід до `P95`/`P99`.
- Слабо досліджено в корпусі: вплив безпеки/TLS на `P99`, розподілене трасування в асинхронних системах, енергоефективність архітектур, пам'ять розподілених JVM-вузлів і предиктивне масштабування; нативна межа JVM ↔ C/C++ не представлена взагалі.

Промпт:

```
Проаналізуй усі роботи як один корпус.

1. Витягни конкретні проблеми.
2. Нормалізуй різні формулювання однієї проблеми.
3. Згрупуй у 5–10 кластерів.
4. Для кожного:

- назва;
- опис;
- які роботи;
- частота;
- причини;
- типові рішення.

5. Визнач:

- найчастіші проблеми;
- рідкісні;
- багаторазово розв’язані;
- потенційно underexplored.

OUTPUT: Problem Map Frequency Table Already well-covered Potentially underexplored

Підкріплюй висновки джерелами.
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Пошук явних і виведених суперечностей, архітектурних компромісів та розривів в оцінюванні по 10 роботах — [[03_Contradiction Map|pz2/02_notebok_llm/03_Contradiction Map.md]].

Що взято для ланцюжка:

- Виявлено 8 явних і 6 виведених протиріч, що прямо підказують дослідницькі питання (RQ).
- Економія ресурсів не дорівнює вищій швидкості: реактивна модель скоротила потоки на 90% і heap на 49%, але синхронна була на 15% швидшою (`M1`); а мікробенчмарк приховує різницю в піковій пам'яті (746 МБ проти 1 об'єкта) і часі до першого байту (`M12`).
- `Backpressure` і буфери мають ціну: чистий `backpressure` або батчінг збільшують затримку на слабкому трафіку (`M13`), одна повільна стадія зупиняє весь `LMAX Disruptor` (`M11`), а зовнішня Kafka додає десятки мс затримки (`M6` проти `M8`).
- Масштабування через багато JVM-контейнерів у GKE дало лише 1,84× через витрати пам'яті проти 15,94× в одній JVM, але й у межах однієї JVM ріст ядер впирається в lock contention (`M9`).
- Половина корпусу доводить непридатність середніх метрик (`M2, M7, M12, M13`), тоді як `M6` і `M8` оцінюють системи лише за середніми; `M1` показує сильний вплив GC, але `M6, M9, M11` його не контролюють.

Промпт:

```
Шукай:
1. явні протиріччя авторів;
2. суперечності між вимогами і можливостями рішень;
3. суперечливі результати;
4. method trade-offs;
5. technology trade-offs;
6. evaluation contradictions;
7. research-practice contradictions.

Для кожного:
- формулювання;
- тип;
- джерела;
- які твердження конфліктують;
- важливість для моєї теми;
- чи може стати основою RQ.

Відокремлюй:
EXPLICIT CONTRADICTION
INFERRED CONTRADICTION
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Витяг і нормалізація термінів корпусу за 7 категоріями (A–G), формування рейтингу Top-30 та пошукових запитів у [[04_Keyword Taxonomy|pz2/02_notebok_llm/04_Keyword Taxonomy.md]].

Що взято для ланцюжка:

- Створено єдиний українсько-англійський словник із синонімами та частотністю: найчастіші поняття — конкурентність, реактивна/подієва обробка, `backpressure`, `P95`/`P99`, пропускна здатність, паузи GC і моніторинг JVM.
- Підготовлено 10 коротких пошукових термінів і 10 Boolean-запитів для Google Scholar / IEEE / ACM / Scopus, зокрема точні запити на перетині `Virtual Threads / Loom`, `JNI / FFM`, `pinning`, `backpressure` та `off-heap / GC`.

Промпт:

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

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Розбір методів дослідження, збору даних, аналізу, реалізації та оцінювання для кожної з 10 робіт і групування їх у 8 методологічних напрямів у [[05_Research Methods Map|pz2/02_notebok_llm/05_Research Methods Map.md]].

Що взято для ланцюжка:

- У корпусі переважають 3 групи методів (по 60% робіт): навантажувальне тестування/бенчмаркінг, контейнеризація стендів (`Docker`/`K8s`) і збір телеметрії (`Prometheus`/`JMX`/`VisualVM`), а також асинхронно-реактивна реалізація (50%).
- Рідкісні, але найсильніші для нашого дослідження практики: сегментоване A/B-тестування з ін'єкцією збоїв (`M2, M13` — 20%), математичні моделі й робастна статистика `MAD`/`EWMA` (`M2, M9, M13` — 30%) та принцип `shared library` (`M11` — тестувати бойову реалізацію, а не спрощений макет).

Промпт:

```
Для кожної роботи визнач:
- research method;
- data collection method;
- analysis method;
- implementation method;
- evaluation method.

Потім згрупуй methods.

Для кожного:
- назва;
- кількість робіт;
- приклади;
- які проблеми;
- strengths;
- limitations;
- придатність для моєї теми.
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Повторний запуск запиту на класифікацію методів по 10 роботах із підтвердженням 8 методологічних груп та технологічного профілю корпусу у [[06_Technology Landscape|pz2/02_notebok_llm/06_Technology Landscape.md]].

Що взято для ланцюжка:

- Промпт і структура результату (таблиця по 10 роботах + 8 груп методів) дублюють `05_Research Methods Map`, що підтверджує відтворюваність класифікації.
- Прослідковується базовий технічний стек корпусу: JVM (`JDK 1.8 / 11 / 21`, Kotlin, Scala, Java), реактивні інструменти (`Spring Reactor`, `ZIO`, `LMAX Disruptor`), контейнери (`Docker`, `Testcontainers`, `GKE`) та спостережуваність (`Prometheus`, `JMX Exporter`, `Grafana`, `tc netem`).

Промпт:

```
Для кожної роботи визнач:
- research method;
- data collection method;
- analysis method;
- implementation method;
- evaluation method.

Потім згрупуй methods.

Для кожного:
- назва;
- кількість робіт;
- приклади;
- які проблеми;
- strengths;
- limitations;
- придатність для моєї теми.
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Детальна реконструкція експериментів усіх 10 робіт, класифікація на 7 типів, аналіз слабких дизайнів і 6 принципів посилення нашого експерименту у [[07_Experiment Reconstruction|pz2/02_notebok_llm/07_Experiment Reconstruction.md]].

Що взято для ланцюжка:

- Виділено 7 типів експериментів: порівняльне/факторне тестування (`M1, M6, M7, M8`), сегментоване A/B з емуляцією збоїв (`M13`), хаос-інженерія (`M2`), синтетичний DEVStone (`M9`), історичний бектестинг (`M11`), мікробенчмаркінг (`M12`) та безекспериментальний огляд (`M4`).
- Головні недоліки корпусу: тести на одному ноутбуці без повторень і довірчих інтервалів (`M1, M6, M7, M8`), опора на середню затримку (`M6, M8`), спрощені заглушки `Thread.sleep`/Фібоначчі (`M6, M7, M8`) та неконтрольовані GC і JIT-прогрів (`M6, M9, M11`).
- Що беремо у свій стенд: 5-сегментний A/B-сценарій + 10–30 повторень із перезапуском контейнера (`M13` + `M2`), реальний нативний C/C++ шар (JNI/FFM) замість `sleep`, контроль `G1GC`/`ZGC` + JMX/RSS, метрики `P50/P95/P99/P99.9` + goodput + глибина черги, 4–5 стратегій `backpressure` в одній JVM і принцип `shared library` (`M11`).

Промпт:

```
Для КОЖНОЇ роботи знайди та реконструюй експеримент:

ID
Research question / що перевіряли
Hypothesis
Independent variable
Dependent variable
Baseline / comparator
Dataset / sample
Experimental procedure
Number of runs / participants
Metrics
Statistical methods
Main result
Threats / limitations

Якщо формального експерименту немає:
напиши «формальний дослідницький експеримент не виявлено» і опиши фактичне evaluation.

Потім:
1. класифікуй experiment types;
2. знайди patterns;
3. знайди слабкі designs;
4. запропонуй, як мій експеримент може бути сильнішим.
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Аналіз повторюваних тем, прототипів, стеків і локальної новизни по 10 роботах із формуванням `ALREADY DONE LIST` та `DUPLICATION RISK LIST` у [[08_Saturation Analysis|pz2/02_notebok_llm/08_Saturation Analysis.md]].

Що взято для ланцюжка:

- Уже багаторазово зроблено: порівняння блокуючої та реактивної моделей (`M1, M7, M12`), бенчмарки зовнішніх брокерів і gRPC (`M6, M8`), розмежування CPU/I/O (`M7, M9`), мережевий `backpressure` на `ZIO + Prometheus/JMX` (`M13`) та локальні стенди з `Thread.sleep`/Фібоначчі.
- Високі ризики дублювання: загальний `Spring MVC vs Reactor` (`M1`), перенесення стеку `M13` без нативної специфіки, або заміна реальних нативних викликів синтетичними паузами (`M7, M9`).
- Чітка зона нашої унікальності: межа **JVM ↔ Native (JNI / FFM)**, вплив нативних блокувань на `carrier pinning` віртуальних потоків, safepoints, некерована пам'ять (`RSS` проти `Heap`) і `backpressure` на вході до нативного пулу.

Промпт:

```
Визнач:
1. які теми повторюються;
2. які прототипи створювалися багато разів;
3. які stacks повторюються;
4. які experiment patterns шаблонні;
5. які claims of novelty виглядають локальними;
6. що в моїй темі ризикує дублювати попередні роботи.

Створи:
ALREADY DONE LIST
DUPLICATION RISK LIST

Для кожного пункту наведи джерела.
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Пряме зіставлення нашої теми, проблеми, Research Gap і гіпотези з оновленим корпусом із 10 магістерських робіт у [[Syntethis|pz2/03_syntehis/Syntethis.md]].

Що взято для ланцюжка:

- Визначено 5 найближчих робіт: `M1` (потоки, heap і GC у JVM), `M11` (Java 21 Virtual Threads + `LMAX Disruptor`), `M13` (еталонний JVM A/B-стенд, JMX, `P95`, `backpressure`), `M7` (блокування спільних потоків руйнує `P99` сусіднього I/O) та `M9` (пули потоків JVM і пам'ять).
- Підтверджено повну унікальність нашої ніші: у корпусі взагалі немає досліджень межі **JVM ↔ Native (JNI/FFM)**, зворотних викликів (`upcalls`), `carrier pinning` (`JDK 21` проти `JDK 25`), подій `JFR` та вимірювання `RSS/NMT`.
- Ключові правки до дизайну: прибрати загальні порівняння «платформні vs віртуальні потоки» та зовнішніх брокерів; розділити блокуючий C-виклик і CPU-bound + `upcall`; уточнити роль файлового I/O; зафіксувати або порівняти GC (`G1GC`/`ZGC`); додати `JFR (jdk.VirtualThreadPinned)`, `RSS/NMT` і 4 baselines (без ізоляції, Bulkhead + Backpressure, виділений пул платформних потоків, розширення пулу носіїв).

Промпт:

```
МОЯ ТЕМА:
Експериментальне дослідження продуктивності та розробка патернів ізоляції пулу носіїв віртуальних потоків при взаємодії через FFM та JNI під контрольованим навантаженням.

(EN: Empirical Performance Evaluation and Carrier-Pool Isolation Patterns for Virtual Threads Across the FFM and JNI Boundary Under Controlled Pressure.)

МОЯ ПРОБЛЕМА:
При переведенні високонавантажених сервісів на віртуальні потоки та заміні традиційного JNI на Panama FFM API виникає проблема неконтрольованого закріплення потоків-носіїв (carrier pinning). Нативні виклики та зворотні виклики (callbacks) блокують спільні потоки процесора, що призводить до деградації сусідніх операцій вводу-виводу (сокетних і файлових), які виконуються на тому ж пулі носіїв. При цьому відсутні систематичні емпіричні дані щодо меж стійкості такої системи та ефективності прикладних патернів ізоляції ресурсів.

МОЯ RESEARCH GAP:
Попри усунення закріплення потоків-носіїв у блоках `synchronized` починаючи з JDK 24 (JEP 491), закріплення на нативних C/C++-фреймах, при зворотних викликах із нативного коду в Java (callbacks) та в окремих операціях файлового I/O збереглося як обмеження JVM.

За результатами аналізу рецензованої літератури 2024–2026 рр. (статус прогалини: **OPEN**), жодна з наявних робіт не поєднує:

1. **Контрольоване, стратифіковане за версіями JVM (JDK 21 проти JDK 25) порівняння** прямих і зворотних викликів JNI та Panama FFM API поруч із мережевим і файловим I/O під навантаженням на обмежений пул носіїв за сталих ресурсних бюджетів.
2. **Кількісну оцінку межі стійкості планувальника** — критичного співвідношення навантаження, розміру пулу носіїв і тривалості нативних викликів, за якого виникає голодування пулу носіїв та різке зростання хвостових затримок ($P_{99}$) сусідніх операцій I/O.
3. **Порівняльну оцінку механізмів захисту пулу носіїв** — застосування механізму зворотного тиску (backpressure / семафорного обмеження Bulkhead), виділеного пулу платформних потоків та масштабування пулу носіїв — за компромісом між затримкою $P_{99}$ та витратами пам'яті (Heap і RSS).


МОЯ ГІПОТЕЗА:
для коротких нативних викликів FFM має нижчі витрати переходу, ніж JNI, але за тривалого блокування або наявності зворотних викликів обидва інтерфейси спричиняють однакове зростання P₉₉ у сусідніх сокетних потоках, щойно кількість одночасних задач перевищує розмір пулу носіїв; семафорне обмеження (Bulkhead) утримує затримки сокетних операцій поблизу базового рівня з меншими витратами пам'яті (Heap і RSS), ніж розширення пулу носіїв.

Порівняй мою тему з усім корпусом.

Визнач:
1. найближчі 5 робіт;
2. збіги;
3. відмінності;
4. що вже реалізовано;
5. duplication risks;
6. differentiation opportunities;
7. що уточнити;
8. що прибрати;
9. що додати.

OUTPUT:
Similarity Matrix
Duplication Risks
Differentiation Opportunities
Recommended revised topic wording
```

---

> DATE: 2026-12-05
> Auto
> Notebook LLM
> [MB]

Підсумковий звіт із 15 пунктів по оновленому корпусу з 10 магістерських робіт, який зводить результати в план дій для дипломної роботи — [[Final|pz2/03_syntehis/Final.md]].

Що взято для ланцюжка:

- Зведено повну картину корпусу (10 магістерських робіт 2024–2026 рр.: 7 ХНУРЕ, 2 НаУКМА, 1 КПІ), 10 кластерів проблем, 6 головних протиріч, 8 груп методів, 5 технологічних шарів, 7 типів експериментів та вільну нішу нашої теми.
- Зафіксовано 6 змін до методики дослідження: реальний блокуючий і CPU+`upcall` C-код, контроль `G1GC`/`ZGC`, обов'язкові метрики `JFR (jdk.VirtualThreadPinned)` + `RSS/NMT` + `P50/P95/P99/P99.9`, 4 сильні baselines, 15–30 прогонів у 5 сегментах та чітка роль файлового I/O.
- Підготовлено 2 уточнені формулювання теми (з явною віссю `JDK 21–25` або акцентом на `backpressure` та ізоляцію сусіднього I/O) і 5 цільових питань для узгодження з науковим керівником.

Промпт:

```
На основі ВСІХ джерел сформуй звіт:

1. Корпус:
   - кількість;
   - університети;
   - роки;
   - спеціальності.
2. Основні проблеми.
3. Основні протиріччя.
4. Top keywords.
5. Карта методів.
6. Карта технологій.
7. Типи експериментів.
8. Типові baselines і metrics.
9. Що вже зроблено багато разів.
10. Які можливості лишаються.
11. Найближчі роботи до моєї теми.
12. Duplication risks.
13. Що змінити у моєму research design.
14. Рекомендоване уточнене формулювання теми.
15. 5 питань до наукового керівника.
```

---

# ПЗ 3

> DATE: 2026-12-05
> gemini-4-neon-medium
> Gemini
> [MB]

Побудова пошукового словника для препринт-архівів (arXiv, Hugging Face Papers, OpenReview, TechRxiv) у `pz3/01_arxiv/01_Preprint Search Vocabulary.md`.

Що взято для ланцюжка:

Сформовано таблицю термінів (групи A–E), 6 категорій arXiv, 10 запитів у синтаксисі arXiv, 5 запитів для Hugging Face Papers та перелік шумових термінів для систематичного пошуку препринтів.

Промпт:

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

---

> DATE: 2026-12-07
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Фільтрація та аналіз результатів запиту `hf-1.json` (Hugging Face Papers) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

Після виключення робіт про LLM переглянуто 8 препринтів: відібрано 2 кандидати (`P26`, `P27`) і відхилено 6.

Промпт:

```
ЗАДАЧА
Проаналізуй пошукові запити:
- @[pz3/01_arxiv/results/hf-1.json]

Відфільтруй та відкинь за допомогою пайтона всі роботи про LLM.
Знайди відповідні або суміжні до моєї теми роботи на основі summary.
Роби висновок про суміжність на основі профілю @pz3/00_init/Profile.md .
Відкидай непов'язані відразу та не записуй їх.

РЕЗУЛЬТАТ
Запиши в @pz3/01_arxiv/02_journal.md статистику по прийнятим та не прийнятим. Не записуй взагалі непотрібні роботи до ## Витягнуті
результати з `.atom`-файлів лише суміжні та можливо суміжні.
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Фільтрація та аналіз результатів запиту `hf-2.json` (Hugging Face Papers) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

Переглянуто 35 препринтів без LLM-робіт: додано 1 нового кандидата (`P28`), виявлено 2 дублікати та відхилено 32 роботи.

Промпт: 

```
ЗАДАЧА
Проаналізуй пошукові запити:
- @[pz3/01_arxiv/results/hf-2.json]

Відфільтруй та відкинь за допомогою пайтона всі роботи про LLM.
Знайди відповідні або суміжні до моєї теми роботи на основі summary.
Роби висновок про суміжність на основі профілю @pz3/00_init/Profile.md .
Відкидай непов'язані відразу та не записуй їх.

РЕЗУЛЬТАТ
Запиши в @pz3/01_arxiv/02_journal.md статистику по прийнятим та не прийнятим. Не записуй взагалі непотрібні роботи до ## Витягнуті
результати з `.atom`-файлів лише суміжні та можливо суміжні.
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Фільтрація та аналіз результатів запиту `hf-3.json` (Hugging Face Papers) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

Переглянуто 37 препринтів без LLM-робіт: додано 2 нових кандидатів (`P29`, `P30`), виявлено 3 дублікати та відхилено 32 роботи.

Промпт: 

```
ЗАДАЧА
Проаналізуй пошукові запити:
- @[pz3/01_arxiv/results/hf-3.json]

Відфільтруй та відкинь за допомогою пайтона всі роботи про LLM.
Знайди відповідні або суміжні до моєї теми роботи на основі summary.
Роби висновок про суміжність на основі профілю @pz3/00_init/Profile.md .
Відкидай непов'язані відразу та не записуй їх.

РЕЗУЛЬТАТ
Запиши в @pz3/01_arxiv/02_journal.md статистику по прийнятим та не прийнятим. Не записуй взагалі непотрібні роботи до ## Витягнуті
результати з `.atom`-файлів лише суміжні та можливо суміжні.
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Фільтрація та аналіз результатів запиту `hf-4.json` (Hugging Face Papers) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

Переглянуто 37 препринтів без LLM-робіт: нових кандидатів не виявлено (3 дублікати, 34 відхилено).

Промпт: 

```
ЗАДАЧА
Проаналізуй пошукові запити:
- @[pz3/01_arxiv/results/hf-4.json]

Відфільтруй та відкинь за допомогою пайтона всі роботи про LLM.
Знайди відповідні або суміжні до моєї теми роботи на основі summary.
Роби висновок про суміжність на основі профілю @pz3/00_init/Profile.md .
Відкидай непов'язані відразу та не записуй їх.

РЕЗУЛЬТАТ
Запиши в @pz3/01_arxiv/02_journal.md статистику по прийнятим та не прийнятим. Не записуй взагалі непотрібні роботи до ## Витягнуті
результати з `.atom`-файлів лише суміжні та можливо суміжні.
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Фільтрація та аналіз результатів запиту `hf-5.json` (Hugging Face Papers) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

Переглянуто 25 препринтів без LLM-робіт: додано 1 нового кандидата (`P31`), виявлено 1 дублікат та відхилено 23 роботи.

Промпт: 

```
ЗАДАЧА
Проаналізуй пошукові запити:
- @[pz3/01_arxiv/results/hf-5.json]

Відфільтруй та відкинь за допомогою пайтона всі роботи про LLM.
Знайди відповідні або суміжні до моєї теми роботи на основі summary.
Роби висновок про суміжність на основі профілю @pz3/00_init/Profile.md .
Відкидай непов'язані відразу та не записуй їх.

РЕЗУЛЬТАТ
Запиши в @pz3/01_arxiv/02_journal.md статистику по прийнятим та не прийнятим. Не записуй взагалі непотрібні роботи до ## Витягнуті
результати з `.atom`-файлів лише суміжні та можливо суміжні.
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Фільтрація та аналіз результатів 5 пошукових запитів Zenodo (`pz3/01_arxiv/results/zenodo/head.md`) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

За запитами `zenodo-1`–`zenodo-5` знайдено 6 не-LLM записів, із яких додано 4 нових кандидати (`P33`–`P36`, ще 2 — дублікати).

Промпт: 

```
ЗАДАЧА
Проаналізуй пошукові запити:
- @[pz3/01_arxiv/results/zenodo/head.md]
Запити відповідють порядку HF у @pz3/01_arxiv/01_Preprint Search Vocabulary.md

Відфільтруй та відкинь за допомогою пайтона всі роботи про LLM. Не враховуй ці роботи в статистику.
Знайди відповідні або суміжні до моєї теми роботи на основі summary.
Роби висновок про суміжність на основі профілю @pz3/00_init/Profile.md .
Відкидай непов'язані відразу та не записуй їх.

РЕЗУЛЬТАТ
Запиши в @pz3/01_arxiv/02_journal.md статистику по прийнятим та не прийнятим. Не записуй взагалі непотрібні роботи до ## Витягнуті
результати з `.atom`-файлів лише суміжні та можливо суміжні.
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Автоматизований скринінг усіх 36 кандидатів (`P01`–`P36`) через arXiv API та Zenodo API з оцінкою релевантності (1–5) і кодами виключення (`E1`–`E6`) у `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

До корпусу включено 19 джерел (`Include = YES`), виключено 17 (`E1` — 1, `E3` — 2, `E4` — 14; дублікатів `E2`, відкликаних `E5` та перетинів із ПЗ2 `E6` не виявлено).

Промпт: 

```
ЗАДАЧА
За допомогою запитів до arxiv скрипту на пайтон, витягуй Abstract до кожного входжень із @[pz3/01_arxiv/02_journal.md] таблиці
Витягнуті результати.
Перевряй чи є пдф або хтмл.
Проаналізуй поступово кожне входження окремо.
Зроби висновок про релевалатність до теми @[pz3/00_init/Profile.md] від 1 до 5.
Дай критерій якщо це джерело не підходить. Коди причин виключення: E1 немає повного тексту; E2 дублікат; E3 позиційний текст без даних;
E4 поза темою; E5 відкликано; E6 використано в ПЗ2.

РЕЗУЛЬТАТ
На основі аналізу зроби висновок чому включати або не включати це джерело. Та дозаповни таблицю в @[pz3/01_arxiv/02_journal.md] .
Include YES/NO | Причина (код критерію). Напиши окремо висновок про те чому це не підходить в @[pz3/01_arxiv/02_journal.md] .
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Оцінка довіри до 19 включених джерел (`Include = YES`) за опублікованими версіями, цитуваннями, відкритими обговореннями та відповідністю дизайну оцінювання у `pz3/01_arxiv/03_confidence.md`.

Що взято для ланцюжка:

Підтверджено опубліковані версії для 13 із 19 робіт (зокрема SIGMOD, TOSEM, JSS, ICPE, IPDPS, UCC, HPCA, IJCAI); 18 джерел отримали оцінку `YES`, а `P35` — `NO` через непідтверджену методологію та відсутність відкритих артефактів.

Промпт: 

```
ЗАДАЧА
Створи таблицю в @[pz3/01_arxiv/03_confidence.md] :
тег | опубілкована версія | цитування | відкриті рецензії / обговорення | дизайн оцінювання відповідає висновкам YES / NO.
Заповни лише включними джерелами (Include - YES) із @[pz3/01_arxiv/02_journal.md] 

РЕЗУЛЬТАТ
Таблиця в @[pz3/01_arxiv/03_confidence.md]
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Перейменування PDF-файлів препринтів у `pz3/03_works/` за єдиним патерном `<tag>_<archive>_<year>_<FirstAuthor>_<short-title>.pdf` на основі таблиці «Витягнуті результати» в `pz3/01_arxiv/02_journal.md`.

Що взято для ланцюжка:

Стандартизовано імена файлів корпусу препринтів `P01`–`P26` у `pz3/03_works/` для подальшого аналізу в NotebookLM і верифікації.

Промпт:

```
ЗАДАЧА
Перейменуй роботи в @pz3/03_works/ за патерном: <tag>_<archive>_<year>_<FirstAuthor>_<short-title>.pdf.
Використовуй данні із таблиці "Витягнуті результати" @[pz3/01_arxiv/02_journal.md] , де є тег | назва | автори | архів .
Поточна назва файлу відповідає індефікатору із таблиці "Витягнуті результати" @[pz3/01_arxiv/02_journal.md]

РЕЗУЛЬТАТ
Прейменовані файли за тегом в  @pz3/03_works/
```

---

> DATE: 2026-12-08
> gemini-4-neon-medium
> Gemini / CLI

Верифікація основних тверджень у `pz3/04_notebook_llm/09_Final PZ3 Synthesis.md` за повними текстами 18 PDF-препринтів у `pz3/03_works/` та виправлення виявлених невідповідностей.

Що взято для ланцюжка:

Підтверджено ключові кількісні результати всіх 18 робіт і виправлено 5 невідповідностей у `09_Final PZ3 Synthesis.md` (метадані категорій, частка відкритих артефактів, частка опублікованих версій та технічні деталі стенда `P01`).

| Тег(и) | Твердження у `09_Final PZ3 Synthesis.md` | Факт у PDF (`pz3/03_works/`) / метаданих | Виправлення |
| --- | --- | --- | --- |
| `P01`–`P26` | Явний код категорії arXiv зафіксовано лише для `P01` (`cs.PF`) | Усі 18 PDF мають штамп arXiv-категорії на 1-й сторінці (`cs.DC`, `cs.SE`, `cs.PF`, `cs.DB`, `cs.CR`, `cs.PL`, `cs.LG`, `cs.NI`) | Оновлено розподіл усіх 18 категорій у розд. 1 |
| `P02`, `P17` | Відкритий код/артефакти мають 12 із 18 робіт (66,7%) | У PDF `P02` (`S4Plus/CGO-ARTIFACT`) та `P17` (`usi-dag/MapReplay` + Zenodo) також є публічні артефакти — загалом 14 із 18 (77,8%) | Додано `P02` і `P17`, оновлено частку до 14/18 |
| `P02`–`P04`, `P07`, `P11`, `P14`, `P19`, `P22` | Опубліковану версію мають 4 із 18 (22,2%), а `P22` на рецензуванні | Підтверджено 12 із 18 (66,7%) опублікованих/прийнятих версій (зокрема `P02`, `P03`, `P04`, `P07`, `P11`, `P14`, `P19` і вже опублікована `P22` в IJCAI 2026) | Оновлено частку до 12/18 і перелік видань |
| `P01`, `P17` | `bare-metal із вимкненим Turbo Boost/SMT, як у P01 і P17` | У `P01` вимкнено лише Turbo Boost, а SMT увімкнено (`SMT 2`); обидва параметри вимкнено в `P17` | Розділено посилання на `P01` (Turbo Boost) і `P17` (SMT) |
| `P01`, `P20` | `cgroups + CPU pinning (як у P01 і P20)` | У `P01` прямо вказано `no pinning`; CPU pinning використано лише в `P20` | Залишено `P20` для `cgroups + CPU pinning`, а `P01`/`P17` — для bare-metal |

Промпт:

```
ЗАДАЧА
Виділи основні твердежння іщ @[pz3/04_notebook_llm/09_Final PZ3 Synthesis.md]. 
Перевіри ці твердження на основні посилання на тег роботи із @[pz3/03_works] де <тег>_ ... .pdf.
Знайди невідповідності та виправ їх.

РЕЗУЛЬТАТ
Запиши невідповідності до @[Research Log.md] у вигляді таблиці. пиши коротко із посиланями за допомогою тегів
```

---

# ПЗ 4

> DATE: 2026-12-09
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Формування початкового профілю та специфікації систематичного огляду у `pz4/00_init/Profile.md` на основі результатів ПЗ1–ПЗ3 без змішування корпусів.

Що взято для ланцюжка:

Заповнено шаблон `PICOC` та сформульовано `RQ-L1`–`RQ-L4` із простежуваністю тегів джерел; очищену версію специфікації передано в [[01_Review Specification Critic]].

Промпт:

```
ЗАДАЧА
На основі данних:
- @pz1/06_topics/TE-1.md
- @pz2/03_syntehis/Final.md , @pz2/03_syntehis/Syntethis.md
- @pz3/04_notebook_llm/09_Final PZ3 Synthesis.md

Не змішуй корпуси данних. Обов'язково став теги в дужках після згадування звідки інформація взята. Загальний вигляд тегу: PZ-<номер пз (pz<N>)>-<номер категорії із назви>-<назва файлу> приклад: "PZ-3-04-09_Final PZ3 Synthesis" для @pz3/04_notebook_llm/09_Final PZ3 Synthesis.md, "PZ-1-06-TE-1" для @pz1/06_topics/TE-1.md .

Копіюй інформацію без зміни сенсу та виведених данних. Де необхідно вивести (infer) висновок залишай помітку `[INFER: <тег із шаблону>, ...]`.

РЕЗУЛЬТАТ
Розписаний шаблон у файлі @pz4/00_init/Profile.md . Користуйся підказкою в цьоу файлі для розписання за метокою PICOC.
```

---

> DATE: 2026-12-09
> gemini-4-neon-high
> Gemini
> Additional: cross-memory: off
> [MB]

Критичний аудит специфікації систематичного огляду (`PICOC`, `RQ-L1`–`RQ-L4`, критерії `I1`–`I4` / `E1`–`E7`) у [[01_Review Specification Critic]].

Що взято для ланцюжка:

Уточнено межі кожного `RQ-L`, відокремлено критерії відбору від пошукових термінів і затверджено фінальний протокол скринінгу (`I1`–`I4`, `E1`–`E7`) для [[02_Multi-System Query Builder]].

Промпт:

```
ROLE
Виступай як скептичний рецензент систематичних оглядів у програмній інженерії (знаєш настанови Kitchenham & Charters, Wohlin, SEGRESS).

INPUT
[Вставлено специфікацію огляду з pz4/00_init/00_Профіль і специфікація огляду (без тегів).md]

TASK
1.Перевір, чи кожне RQ-L відповідає на одне проєктне рішення.
2.Знайди RQ-L, що перекриваються або надто широкі.
3.Перевір PICOC: які елементи краще використати як критерії, а не як пошукові терміни.
4.Знайди критерії відбору, які неможливо однозначно застосувати.
5.Запропонуй покращене формулювання.

RULES
Не вигадуй джерел. Не пропонуй тему замість моєї.

OUTPUT
Таблиця «Елемент | Проблема | Пропозиція» + оновлена специфікація.
```

---

> DATE: 2026-12-09
> gemini-4-neon-high
> Gemini
> Additional: cross-memory: off
> [MB+]

Побудова пошукових запитів для всіх 4 питань огляду (`RQ-L1`–`RQ-L4`) під різні академічні системи у [[02_Multi-System Query Builder]].

Що взято для ланцюжка:

Сформовано матрицю запитів для Scopus, Google Scholar, Semantic Scholar / Asta, Elicit, Consensus і Google Scholar Labs та позначено шумні терміни для подальшого збору корпусу в `pz4/library/head.md`.

Промпт:

```
ROLE
Виступай як науковий бібліограф з інженерії програмного забезпечення.

INPUT
Специфікація огляду:
[Вставлено оновлену специфікацію з [[01_Review Specification Critic]]]

TASK
Для кожного RQ-L склади:
1.1 булевий рядок для Scopus (TITLE-ABS-KEY) — для тих, хто має доступ;
2.2 короткі запити для Google Scholar (з лапками, без складної вкладеності);
3.2 запити природною мовою для Semantic Scholar / Asta Paper Finder (з умовами: тип дослідження, роки, контекст);
4.1 питання для Elicit + 6 стовпців для таблиці вилучення;
5.2 твердження «так/ні» для Consensus;
6.1 питання для Google Scholar Labs.

RULES
Не вигадуй статті, авторів, DOI.
Позначай терміни, що можуть дати багато шуму.

OUTPUT
Таблиця «RQ-L | Система | Запит».
```

---

> DATE: 2026-12-09
> Fast
> Consensus
> [ABT]

Перевірка двох тверджень «так/ні» (накладні витрати FFM vs JNI та ефективність семафорного `backpressure` з обмеженою конкурентністю) у [[03_consensus]] за фільтром `2022–2026, Open access`.

Що взято для ланцюжка:

Отримано емпіричні докази для обох гіпотез і після перевірки джерел через OpenAlex додано найрелевантніші роботи (`P52`–`P54`) до `pz4/library/relevant_head.md`.

Промпт:

```
# Запит 1 (From 2022 to 2026, Open access)
The Java Foreign Function and Memory (FFM) API incurs lower call overhead than JNI for high-frequency native invocations.

# Запит 2 (From 2022 to 2026, Open access)
Semaphore-based backpressure with bounded concurrency prevents memory exhaustion and tail latency spikes under server overload.
```

---

> DATE: 2026-12-09
> Auto
> ChatGPT
> Additional: mcp: Consensus
> [MB]

Пошук рецензованих джерел 2023–2026 років для `RQ-L1` через MCP-конектор Consensus у [[04_consensus_chatgpt-RQ-1L]].

Що взято для ланцюжка:

Підтверджено відсутність єдиної роботи, що покриває повний ланцюжок `JNI/FFM/upcalls → carrier pinning → P95/P99 I/O`, і вилучено суміжні рецензовані праці (`P66`–`P72`) для скринінгу.

Промпт:

```
ROLE: You are a research librarian in software engineering.

SOURCE: Use ONLY the connected [Consensus / Scholar Gateway / scite] tool.
If the tool returns nothing relevant, answer "not found". Do not use your own memory to add papers.

TASK: 
Find peer-reviewed studies for this review question:
How do native code calls (JNI, FFM/FFI, upcalls) and carrier-thread pinning cause thread-pool exhaustion and increase tail latency (P95/P99) of concurrent I/O operations in JVM virtual threads or M:N runtimes?

Period: 2023–2026. 

Context: High-concurrency server-side JVM systems (JDK 21–25, Linux) executing mixed socket/file I/O and native C/C++ invocations (JNI, Panama FFM API, upcall callbacks) on virtual threads (Project Loom), subject to carrier-thread pinning and tail-latency (P₉₅, P₉₉) degradation. The scope is restricted to in-process carrier-pool isolation and reproducible JVM benchmarking under fixed memory budgets (Heap, RSS/NMT) and controlled GC, excluding external message brokers and cluster/LLM orchestration.

Keywords: virtual threads, carrier-thread pinning, JNI, Foreign Function and Memory (FFM) API, upcalls, tail latency (P95/P99).

Run at least 3 different tool queries (synonyms, narrower and broader formulations) and merge results without duplicates.

OUTPUT: a table — title | authors | year | venue | DOI or arXiv ID | study type | one-sentence relevance to the question.

RULES:
- Every row must come from the tool output.
- Quote, do not paraphrase, any finding you report (max 25 words).
- Mark preprints explicitly.
- At the end, list which queries you sent to the tool.
```

---

> DATE: 2026-12-09
> Auto-Thinking
> ChatGPT
> Additional: mcp: Wiley Scholar Gateway
> [MB]

Пошук рецензованих джерел 2020–2026 років для `RQ-L2` через MCP-конектор Wiley Scholar Gateway у [[04_consensus_chatgpt-RQ-2L]].

Що взято для ланцюжка:

Отримано часткові докази (13 унікальних статей, 1 релевантне емпіричне дослідження щодо ізоляції виділеного пулу воркерів `P73`), без повного порівняння патернів у JVM.

Промпт:

```
ROLE: You are a research librarian in software engineering.

SOURCE: Use ONLY the connected Scholar Gateway tool.
If the tool returns nothing relevant, answer "not found". Do not use your own memory to add papers.

TASK:
Find peer-reviewed empirical or systems studies answering this review question (RQ-L2):
What in-process thread-pool isolation and backpressure patterns (semaphore bulkhead, dedicated worker pools, carrier-pool scaling, admission control) protect critical-path P95/P99 tail latency in high-load server or JVM applications, and what trade-offs do they exhibit with throughput and memory (Heap/RSS)?

Period: 2020–2026.

Context: High-concurrency server applications and JVM/Linux runtimes under mixed I/O and blocking workloads, focusing on in-process thread-pool isolation, bounded concurrency, backpressure, and tail-latency vs. memory trade-offs (excluding LLM/GPU serving and external message brokers).

Keywords: thread-pool isolation, bulkhead, backpressure, admission control, dedicated worker pools, tail latency, memory overhead.

Run at least 3 different tool queries (synonyms, narrower and broader formulations) and merge results without duplicates.
OUTPUT: a table — title | authors | year | venue | DOI or arXiv ID | study type | one-sentence relevance to the question.
RULES:
- Every row must come from the tool output.
- Quote, do not paraphrase, any finding you report (max 25 words).
- Mark preprints explicitly.
- At the end, list which queries you sent to the tool.
```

---

> DATE: 2026-12-09
> Auto-Thinking
> ChatGPT
> Additional: mcp: Wiley Scholar Gateway
> [MB]

Пошук рецензованих джерел 2020–2026 років для `RQ-L3` через MCP-конектор Wiley Scholar Gateway у [[04_consensus_chatgpt-RQ-3L]].

Що взято для ланцюжка:

За трьома запитами релевантних рецензованих досліджень не знайдено (`not found`), що зафіксовано як підтвердження вузькості літератури щодо стабільного адаптивного керування пулами потоків.

Промпт:

```
ROLE: You are a research librarian in software engineering.

SOURCE: Use ONLY the connected Scholar Gateway tool.
If the tool returns nothing relevant, answer "not found". Do not use your own memory to add papers.

TASK: Find peer-reviewed studies for this review question: 

Which formal models and adaptive concurrency-control algorithms (queueing models, feedback controllers, dynamic thread-pool sizing, stability guardrails) prevent oscillations and preserve low P95/P99 tail latency in server thread pools under non-stationary workloads without high runtime overhead?

Period: 2020–2026. 

Context: High-concurrency server applications and JVM/Linux runtimes under bursty, non-stationary workloads, focusing on dynamic thread-pool sizing, adaptive concurrency control, queueing/feedback models, and stability without oscillations (excluding LLM/GPU serving, cluster autoscaling, and external message brokers).

Keywords: adaptive concurrency control, dynamic thread-pool sizing, queueing models, feedback control, stability, tail latency

Run at least 3 different tool queries (synonyms, narrower and broader formulations) and merge results without duplicates.

OUTPUT: a table — title | authors | year | venue | DOI or arXiv ID | study type | one-sentence relevance to the question.

RULES:
- Every row must come from the tool output.
- Quote, do not paraphrase, any finding you report (max 25 words).
- Mark preprints explicitly.
- At the end, list which queries you sent to the tool.
```

---

> DATE: 2026-12-09
> Auto-Thinking
> ChatGPT
> Additional: mcp: Wiley Scholar Gateway
> [MB]


Пошук рецензованих джерел 2023–2026 років для `RQ-L4` через MCP-конектор Wiley Scholar Gateway у [[04_consensus_chatgpt-RQ-4L]].

Що взято для ланцюжка:

Знайдено 3 суміжні методологічні роботи (`P74`–`P76`), які закривають окремі аспекти ізольованого бенчмаркінгу та спостережуваності, але не весь цільовий стек JVM Virtual Threads + FFM/JNI.

Промпт:

```
ROLE: You are a research librarian in software engineering.

SOURCE: Use ONLY the connected [Consensus / Scholar Gateway / scite] tool.
If the tool returns nothing relevant, answer "not found". Do not use your own memory to add papers.

TASK: Find peer-reviewed studies for this review question: 

Which environment isolation techniques, low-level JVM/OS observability tools, and statistical procedures minimize measurement noise and ensure reproducible performance evaluation of concurrent JVM systems?

Period: 2023–2026. 

Context: High-concurrency server-side JVM systems (JDK 21–25, Linux) executing mixed socket/file I/O and native C/C++ invocations (JNI, Panama FFM API, upcall callbacks) on virtual threads (Project Loom), subject to carrier-thread pinning and tail-latency (P₉₅, P₉₉) degradation. The scope is restricted to in-process carrier-pool isolation and reproducible JVM benchmarking under fixed memory budgets (Heap, RSS/NMT) and controlled GC, excluding external message brok

Keywords: JVM microbenchmarking (JMH), environment isolation (cgroups, CPU pinning, Docker), Java Flight Recorder (JFR), eBPF, Native Memory Tracking (NMT/RSS), statistical reproducibility.

Run at least 3 different tool queries (synonyms, narrower and broader formulations) and merge results without duplicates.

OUTPUT: a table — title | authors | year | venue | DOI or arXiv ID | study type | one-sentence relevance to the question.

RULES:
- Every row must come from the tool output.
- Quote, do not paraphrase, any finding you report (max 25 words).
- Mark preprints explicitly.
- At the end, list which queries you sent to the tool.
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Ітеративний скринінг і оцінювання релевантності (1–7) усіх джерел із пошукових сервісів та таблиць `Snowball` (`Litmaps`, `Connected Papers`, `ResearchRabbit`, `Inciteful`) у `pz4/library/relevant_head.md` за протоколом [[01_Review Specification Critic]].

Що взято для ланцюжка:

Виконувався після кожного додавання джерел із верифікацією DOI, років (`2020–2026`), абстрактів і статусу OA через OpenAlex та Unpaywall; сформовано таблицю зі **106 унікальних робіт** (`P01`–`P106`), із яких **40 включено (`ТАК`)** і **66 відхилено (`НІ`)**.

Промпт:

```
ЗАДАЧА
Проаналізуй джерела в @pz4/library/relevant_head.md TLDR в таблицях Sowball / ## Litmaps.
Перевіряй на OpenAlex Unpaywall та отрмиуй абстракт та інші потрібні поля. Перевіряй правильність доі. Допустимі роки 2020-2026.
Відбери релевантні роботи на основі пошуквого профілю в @pz4/01_search/01_Review Specification Critic.md
Дай оцінку релевантності від 1 до 7. Обов'язково давай відповідь чому релеванта на оснві абстракту роботи.

РЕЗУЛЬТАТ
Запиши в @pz4/library/relevant_head.md реванті роботи в таблицю:
тег (P<N>) | назва | оцінка релевантності 1-7 | Чому релевантна | Чи включати в копус ТАК / НІ

Також додай тег у таблицю Snowball якщо ця увійде у основну таблицю
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Повний аудит усіх робіт у `pz4/library/relevant_head.md` через OpenAlex API та Unpaywall API з перевіркою відкритого доступу, відкликань, дублікатів і додаванням стовпця `Автори`.

Що взято для ланцюжка:

Переведено 13 закритих робіт у `НІ` (`E1`), виявлено 0 відкликаних (`E4`), уточнено рік `P38` (`2022`) та заповнено авторів для всіх записів основної таблиці.

Промпт:

```
Перевір всі роботи в @[pz4/library/relevant_head.md] на OpenAllex та Unpaywall. Зміни статус роботи на включити -- НІ якщо вона:
- невідкрита
- відкликана
- твердження співпадає із @[pz4/01_search/01_Review Specification Critic.md]
- назва рік збігаються

РЕЗУЛЬТАТ
Оновлення онсновна таблиця, додано новий стовпчик: Автори
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Відбір 10–15 найсильніших і найрелевантніших рецензованих робіт (`6–7`) із `pz4/library/relevant_head.md` для формування ядра корпусу ПЗ4 та подальшого snowballing.

Що взято для ланцюжка:

Сформовано таблицю Топ-15 ядра корпусу ПЗ4 (`P66`, `P52`, `P53`, `P54`, `P73`, `P14`, `P61`, `P08`, `P29`, `P31`, `P37` та ін.) із DOI, обґрунтуванням релевантності й унікальністю кожної роботи.

Промпт:

```
ЗАДАЧА
На основі @[pz4/library/relevant_head.md] обери 10-15 найсильніших та відповідних робіт за @[pz4/01_search/01_Review Specification Critic.md] .
Намагайся знйти найближчі роботи та найрелевантніші 6-7.

РЕЗУЛЬТАТ
В кінець @[pz4/library/relevant_head.md] додай таблицю:
тег | назва | doi | чому релевантна | що відрізняє від інших
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Розширення пошукових запитів у [[02_Multi-System Query Builder]] (`RQ-L1`–`RQ-L4`) для збільшення покриття академічного корпусу в межах суміжних напрямів.

Що взято для ланцюжка:

Оновлено матрицю ширших запитів для повторного збору робіт у Google Scholar Labs (`A107`–`A113`) і доповнення основного корпусу ПЗ4 (`A108`, `A113`).

Промпт:

```
Перепиши заити в @[pz4/01_search/02_Multi-System Query Builder.md] на більш широкі при цьому щоб стсувалися той чи іншою сфери.
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Аналіз публікацій викладачів кафедри ХНУРЕ (`D01` — Д. Колесников, `D02` — О. Матвієнко) через OpenAlex API та заповнення кафедральних карток у [[05_nure]] за критеріями [[01_Review Specification Critic]].

Що взято для ланцюжка:

Верифіковано DOI, статус OA та релевантність обох робіт: `D01` відхилено (`3/7`, `E1`, `E3`), а `D02` (СМО з обмеженою чергою та пріоритезацією за розміром) включено до корпусу ПЗ4 (`5/7`, `ТАК`).

Промпт:

```
ЗАДАЧА
Проаналізуй @[pz4/01_search/05_nure.md] на основі посиланнь:
- https://doi.org/10.36074/grail-of-science.09.06.2023.37
-https://doi.org/10.30837/bi.2024.1(100).05

Проаналізуй за допомогою OpenAlex. Зроби припущення та релевантість роботи на основі критеріїв із @[pz4/01_search/01_Review Specification Critic.md]
Дозаповни карти на основі отрманої інформації.

ОРЕЗУЛЬТАТ
Запонені таблиці. Викладачі заповнені вірно
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Аналіз публікації викладача ХНУРЕ В. Кобзева (`D03`, `OpenAlex: W7239681917`, CEUR-WS Vol. 4035) і додавання нової кафедральної картки до [[05_nure]] за протоколом [[01_Review Specification Critic]].

Що взято для ланцюжка:

Підтверджено повний OA `diamond` PDF (14 стор.) та тематичну дотичність (`lock-free` черги, *backpressure*, методика багатопотокового бенчмаркінгу); `D03` включено до корпусу ПЗ4 (`5/7`, `ТАК`).

Промпт:

```
ЗАДАЧА
Проаналізуй @pz4/01_search/05_nure.md на основі:
- OpenAlex ID: W7239681917

Проаналізуй за допомогою OpenAlex. Зроби припущення та релевантість роботи на основі критеріїв із @pz4/01_search/01_Review Specification Critic.md
Дозаповни карти на основі отрманої інформації.

ОРЕЗУЛЬТАТ
Додай нову таблицю на оснвоі попередньою. Не змінюй нічого. Викладача Володимир Кобзев
```

---

> DATE: 2026-12-10
> gemini-4-neon-medium
> Gemini
> Additional: cross-memory: off
> [ABT]

Підготовка шаблону промпту для перевірки дотичності публікацій викладачів кафедри до специфікації систематичного огляду у [[06_Department Relevance Check]].

Що взято для ланцюжка:

Сформовано структурований запит із повною оновленою специфікацією огляду (`RQ-L1`–`RQ-L4`, `PICOC`, `I1`–`I4`, `E1`–`E7`, `QA1`–`QA4`) для подальшої оцінки кафедральних публікацій (`D01`–`D03`) та побудови `Department Bridge`.

Промпт:

```
ROLE
Виступай як науковий керівник магістерських робіт кафедри програмної інженерії.

INPUT
Моя тема і специфікація огляду:
[Вставлено оновлену специфікацію з [[01_Review Specification Critic]]]

Публікації викладачів (бібліографічний опис + анотація): [ВСТАВТЕ 5–10 ЗАПИСІВ]

TASK
Для кожної публікації визнач:
1.тип дотичності (об'єкт / метод / технологія / артефакт / домен / немає);
2.обґрунтування з цитатою з анотації;
3.як публікація може бути використана в моїй роботі;
4.ступінь дотичності: HIGH / MEDIUM / LOW / NONE.

RULES
Не вигадуй змісту публікацій поза наданими анотаціями. Якщо дотичності немає — NONE.

OUTPUT
Таблиця + 3–5 рекомендованих публікацій.
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> [MB]

Структурована інвентаризація всіх 41 рецензованих академічних джерел (`A03`–`A113`) за 14 полями у [[01_Academic Source Inventory]].

Що взято для ланцюжка:

Зведену таблицю методів, бенчмарків, метрик, головних результатів, обмежень і *future work* використано як основу для побудови концептної матриці [[02_ Concept Matrix (Webster & Watson)]] та подальшого синтезу.

Промпт:

```
Проаналізуй усі джерела з префіксом A (академічні). Службові «00_…» використовуй лише як контекст.

Для кожного джерела — один рядок:

ID | Назва | Перший автор | Рік | Видання | Тип публікації | Тип дослідження (SLR / mapping / експеримент / кейс / опитування / бенчмарк / інструмент / теоретична) | RQ-L, на яке відповідає | Метод / артефакт | Дані / бенчмарк | Метрики | Головний результат | Обмеження | Future work

RULES:
- не вигадуй відсутні дані; якщо немає — «не виявлено»;
- кожен рядок — з посиланням на джерело;
- не змішуй інформацію між джерелами;
- результати з розділу Related Work не приписуй цьому джерелу.
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> [MB]

Побудова концептної матриці корпусу `A03`–`A113` за 10 ключовими поняттями (`C1`–`C10`) у [[02_ Concept Matrix (Webster & Watson)]].

Що взято для ланцюжка:

Визначено найбільш і найменш покриті поняття та зафіксовано нульові перетини `C4 × C5 = 0` (Virtual Threads × FFM/JNI) і `C4 × C7 = 0` (Virtual Threads × backpressure/допуск/скасування) як вхід для [[06_Triangulated Gap Map]].

Промпт:

```
Побудуй концептну матрицю корпусу.

1.Визнач 8–12 ключових понять для моєї теми (з урахуванням «00_Профіль і специфікація огляду»): проблеми, методи, властивості артефакту, контексти, види оцінювання.

2.Рядки — джерела A01…Ann; стовпці — поняття.

3.Клітинка: ● — детально досліджено; ○ — згадано; порожньо — немає. Для ● дай короткий зміст (до 10 слів) і посилання.

4.Під матрицею:
- найбільш заповнені стовпці (добре досліджені поняття);
- найменш заповнені стовпці (кандидати в прогалини — НЕ прогалини);
- пари понять, які рідко досліджують разом.

OUTPUT: таблиця + висновки з посиланнями.
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> [MB]

Картування підтверджених тверджень, найсильніших експериментальних дизайнів і суперечностей корпусу `A03`–`A113` у розрізі `RQ-L1`–`RQ-L4` у [[03_Evidence & Contradictions Map]].

Що взято для ланцюжка:

Відокремлено `EXPLICIT` і `INFERRED` висновки та виділено головні суперечності (`A80` vs `A53`, точкові/аналітичні контролери vs конформний MPC `A35`, споживання пам’яті VT у `A03`/`A66`/`A98`) для триангуляції в [[06_Triangulated Gap Map]].

Промпт:

```
Для кожного RQ-L:
1.Які твердження підтверджені кількома незалежними дослідженнями? (ID, тип досліджень)
2.Які твердження підтверджені лише одним дослідженням?
3.Де результати суперечать? Для кожної суперечності:
- твердження A і твердження B з посиланнями;
- можливі причини (різні дані, метрики, контексти, моделі, дизайн);
- тип: evidence / method / evaluation / research-practice contradiction.
4.Які дослідження мають найсильніший дизайн (контрольований експеримент, великий датасет, повторні запуски, промисловий контекст)?
Відокремлюй EXPLICIT (автори прямо пишуть) від INFERRED (випливає зі зіставлення).
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> [MB]

Вилучення теоретичного ядра (*kernel theories*), проєктних принципів, перевірених алгоритмів і відомих антипатернів для майбутнього артефакту в [[04_Solution Core]].

Що взято для ланцюжка:

Сформовано архітектурно-теоретичну основу легкої Java-бібліотеки-обгортки (AIMD `A26`, конформний запас `A35`, *composition masking* `A82`, домени ізоляції `A80`, покласові черги `D02` та перелік антипатернів) для фінального синтезу [[09_Final PZ4 Synthesis]].

Промпт:

```
Мій майбутній артефакт:
Майбутній артефакт поєднує метод ізоляції навантаження та програмний інструмент (легку бібліотеку-обгортку для Java-серверів на віртуальних потоках), які відокремлюють важкі виклики зовнішніх бібліотек від швидкої обробки звичайних запитів користувачів. В основі методу лежить адаптивне керування, що в реальному часі відстежує час відгуку й завантаженість сервісу та автоматично регулює кількість одночасних важких операцій, запобігаючи «заторам» і перевитраті пам’яті під час сплесків трафіку. До інструмента також входить відтворюваний тестовий стенд для порівняння запропонованого підходу зі стандартним виконанням і підтвердження стабільно низького часу відгуку під піковим навантаженням.

З корпусу витягни знання, які можуть стати основою артефакту:
1.Теорії і моделі, на які спираються автори (kernel theories).
2.Перевірені проєктні принципи, патерни, архітектури.
3.Алгоритми й методи з доказами ефективності.
4.Відомі антипатерни і невдалі рішення (що НЕ працює і чому).

Для кожного елемента:
- джерела (ID);
- умови, за яких це працює (контекст, дані, обмеження);
- рівень доказу (LOW / MEDIUM / HIGH);
- як може увійти в мій артефакт.

OUTPUT: таблиця «Елемент | Тип | Джерела | Умови | Доказ | Використання в артефакті».
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> [MB]

Систематизація типів оцінювання, метрик (у співвіднесенні з ISO/IEC 25010), бенчмарків, бейзлайнів і загроз валідності корпусу в [[05_Evaluation Design]].

Що взято для ланцюжка:

Підготовлено чернетку дворівневого дизайну експерименту (`JMH` + мікросервісний стенд, `cgroups + CPU pinning`, покласові `P50/P95/P99`, `JFR`/`RSS`/`NMT`/`eBPF`, 5 бейзлайнів) як вхід для ПЗ7 та [[09_Final PZ4 Synthesis]].

Промпт:

```
Проаналізуй, як у корпусі оцінюють подібні артефакти.
1.Типи оцінювання (контрольований експеримент, кейс-стаді, опитування, бенчмарк, A/B у промисловості, людське оцінювання).
2.Метрики: назва, що вимірює, частота, характеристика якості за ISO/IEC 25010 (якщо можна співвіднести).
3.Бенчмарки й датасети: назва, домен, відкритість.
4.Бейзлайни: з чим порівнюють; наскільки сильні.
5.Загрози валідності, які називають автори (внутрішня, зовнішня, конструктна, висновків).
6.Порівняй з ресурсами оцінювання з ПЗ3 («00_Синтези ПЗ2 і ПЗ3»): що збігається, що нове.
OUTPUT:
Таблиці 1–5 + «Чернетка дизайну оцінювання мого артефакту: тип, метрики, бенчмарк, бейзлайн, головні загрози» з посиланнями на джерела-взірці.
(Цей результат стане вхідним для ПЗ7 «GQM-модель і план експерименту».)
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> [MB+]

Триангуляція 6 кандидатів у дослідницькі прогалини (`GAP-01`–`GAP-06`) за трьома незалежними сигналами (A/B/C) та формування `Gap Evidence Cards` для 3 найсильніших прогалин у [[06_Triangulated Gap Map]].

Що взято для ланцюжка:

Підтверджено 3 найсильніші відкриті прогалини високої впевненості (`GAP-01`, `GAP-02`, `GAP-03`, `HIGH`); картку `GAP-02` передано в [[07_GAP-2_Positioning & Contribution Quadrant]] і додатково перевірено за першоджерелами в `pz4/03_validation/00_head.md`.

Промпт:

```
На основі концептної матриці, карти суперечностей і розділів limitations / future work:
1.Сформулюй 4–8 кандидатів у прогалини.
2.Для кожного:
тип (knowledge / evidence / contradictory evidence / methodological / empirical / practical / context / theoretical);
сигнал A: оглядова робота називає обмеження / future research (ID, цитата);
сигнал B: первинні роботи суперечать або неповні (ID);
сигнал C: найновіша робота корпусу (2025–2026) підтверджує, що питання відкрите (ID);
що могло б спростувати прогалину;
статус: OPEN / PARTIALLY CLOSED / SUBSTANTIALLY CLOSED / REFORMULATED;
рівень впевненості: HIGH (3 сигнали) / MEDIUM (2) / LOW (1).
3.Порівняй з прогалинами з ПЗ1 і ПЗ3: які підтвердилися, які ні.
RULES:
Не стверджуй «ніхто не досліджував»; пиши «у проаналізованому корпусі не виявлено».
Відокремлюй EXPLICIT і INFERRED.
OUTPUT: Gap Evidence Cards для 3 найсильніших прогалин.
Шаблон Gap Evidence Cards:
"""
GAP-ID
Назва
Тип
Контекст
Що відомо
Що невідомо
Чому важливо
Доказ 1
Доказ 2
Доказ 3
Яке дослідження може закрити gap
Що спростує gap
Confidence LOW/MEDIUM/HIGH
"""
```

---

> DATE: 2026-12-10
> Auto
> Notebook LLM
> Related: [[06_Triangulated Gap Map#Картка 2 GAP-02]]
> [MB+]

Позиціювання дослідження навколо `GAP-02`, зіставлення з 5 найближчими роботами корпусу та визначення квадранта внеску за Gregor і Hevner у [[07_GAP-2_Positioning & Contribution Quadrant]].

Що взято для ланцюжка:

Обґрунтовано позиціювання у квадранті **Exaptation** (з елементами **Improvement**), сформульовано формулу позиціювання та 3 варіанти новизни для фінального синтезу [[09_Final PZ4 Synthesis]].

Промпт:

```
МОЯ ТЕМА:
Емпіричне дослідження закріплення потоків-носіїв та патерни ізоляції й зворотного тиску (backpressure) для віртуальних потоків JVM на межі FFM і JNI (JDK 21–25).

МІЙ АРТЕФАКТ:
Метод ізоляції навантаження та легка Java-бібліотека-обгортка з адаптивним керуванням конкурентністю (AIMD / конформний запас + backpressure) для захисту віртуальних потоків від важких нативних/зовнішніх викликів, а також відтворюваний тестовий стенд для порівняння з 4 бейзлайнами.

ОБРАНА ПРОГАЛИНА (GAP-02 — practical / contradictory evidence):
- Суть: відсутність внутрішньо-JVM ізоляції, backpressure та адаптивного керування конкурентністю для захисту пулу носіїв Virtual Threads (JDK 21–25) від важких нативних/зовнішніх викликів під спайковим навантаженням (перетин C4 × C7 = 0).
- Ключові докази:
  • A80 (pBox: сувора ізоляція у великому ПЗ — відкритий виклик; лише P95 без скасування) vs A53 (Atropos: pBox утримує лише 53.9% throughput проти 96% і слабко обмежує P99, але A53 вимагає ручної розмітки скасування).
  • A35 (CloudSafe-TP: конформний MPC знижує порушення P99 SLO на 77.1–89.6% проти точкового ANN — 23.76% та SORA — 10.83%, але реалізовано лише для класичних пулів на OpenJDK 17 без онлайн-оновлення).
  • Суміжні обмеження: A24 (лінійний batch-контролер), A17 (клієнтський HTTP-таймаут із волатильністю без серверного load shedding), A26 (AIMD у Matlab для мережевих вузлів).
- Що невідомо: кількісний компроміс (per-class P99 vs Goodput vs Heap/RSS/NMT) між default ForkJoinPool, статичним Bulkhead, FixedThreadPool, масштабуванням носіїв та легким адаптивним лімітером у JVM Virtual Threads під нативним блокуванням.

ЗАДАЧА:
1.Найближчі 5 академічних джерел до моєї теми: збіги і відмінності за проблемою, методом, артефактом, оцінюванням.
2.Чи існує в корпусі рішення, яке робить мою роботу рутинним дизайном? Якщо так — що змінити.
3.Квадрант внеску за Gregor і Hevner (improvement / exaptation / invention / routine design): аргументи «за» і «проти» з посиланнями.
4.Формула позиціювання:
«Наявні роботи [ID] досліджують X для Y; у контексті Z цього бракує [ID]; отже внесок роботи — …»
5.3 варіанти формулювання новизни (для обговорення з керівником), кожен — з джерелами, які його підтримують, і джерелами, які можуть його спростувати.
```

---

> DATE: 2026-12-11
> Auto
> Notebook LLM
> [MB]

Аналіз публікацій викладачів кафедри (`D02`, `D03`) у зв’язку зі специфікацією огляду та міжнародним академічним корпусом (`A*`) у [[08_Department Bridge]].

Що взято для ланцюжка:

Побудовано таблицю зв’язків `D02`/`D03` із міжнародними джерелами (`A26`, `A35`, `A82`, `A80`, `A53`) та чернетку додатка з бібліографічними описами за ДСТУ 8302:2015 для інтеграції в [[09_Final PZ4 Synthesis]].

Промпт:

```
Проаналізуй публікації викладачів кафедри (джерела з префіксом D) у зв'язку з моєю темою («00_Профіль і специфікація огляду») і ключовими академічними джерелами (A…).
Для кожної публікації D:
1.Який науковий напрям вона представляє?
2.Тип дотичності до моєї теми (об'єкт / метод / технологія / артефакт / домен).
3.Що з неї я можу використати: теоретичну основу, метод, модель, дані, прототип, постановку задачі.
4.Як вона співвідноситься з міжнародними джерелами (A…): продовжує, доповнює, застосовує в іншому контексті.
5.Як моя робота може продовжити цей напрям.
OUTPUT:
Таблиця «D-ID | Напрям | Дотичність | Що використати | Зв'язок з A… | Продовження»
Чернетка додатка «Перелік джерел посилання за науковими напрямами керівника та науковців кафедри програмної інженерії» (бібліографічні описи за ДСТУ 8302:2015 — лише з тих даних, що є в джерелах; відсутні поля позначити «уточнити»).
```

---

> DATE: 2026-12-11
> Auto
> Notebook LLM
> [MB]

Формування підсумкового звіту ПЗ4 за 13 розділами на основі всього академічного й кафедрального корпусу (`41 A* + 2 D*`) та попередніх промптів у [[09_Final PZ4 Synthesis]].

Що взято для ланцюжка:

Отримано цілісний синтез ПЗ4 (відповіді на `RQ-L1`–`RQ-L4`, ядро рішення, дизайн оцінювання, 3 прогалини, позиціювання, каркас розділу 1 магістерської роботи та 5 питань до керівника), з подальшою PDF-валідацією й правками в `pz4/03_validation/00_head.md`.

Промпт:

```
На основі ВСІХ академічних джерел і результатів попередніх промптів сформуй звіт:
1.Корпус: кількість; типи публікацій; роки; видання; системи пошуку; частка знайдених сніжною кулею.
2.Відповіді на кожне RQ-L (3–5 речень з посиланнями).
3.Що доведено, що суперечливо.
4.Ядро рішення для мого артефакту.
5.Рекомендований дизайн оцінювання (тип, метрики, бенчмарк, бейзлайн).
6.Три найсильніші прогалини зі статусом і рівнем впевненості.
7.Позиціювання і квадрант внеску.
8.Зв'язок з дослідженнями кафедри ПІ.
9.Порівняння трьох корпусів: ПЗ2 (локальний), ПЗ3 (препринти), ПЗ4 (академічний).
10.Ризики для новизни і як їх зняти.
11.Уточнене формулювання теми (UA + EN).
12.Каркас розділу 1 «Аналіз предметної області та огляд літератури» магістерської роботи: підрозділи, які RQ-L вони закривають, які джерела (ID) у кожному. Лише каркас, без тексту розділу.
13.5 питань до наукового керівника.
Для кожного суттєвого висновку — посилання на джерела.
Збережіть результати промптів 6–14 як нотатки: «PZ4-06 Inventory», «PZ4-07 Concept Matrix» тощо.
```

---

> DATE: 2026-12-11
> gemini-4-neon-medium
> Gemini / CLI
> [ABT]

Побудова цитатних карток першоджерел (`A08`, `A14`, `A17`, `A24`, `A26`, `A35`, `A42`, `A52`, `A53`, `A66`, `A67`, `A80`, `A82`, `A98`, `A108`, `D02`, `D03`) у `pz4/03_validation/` за повними текстами PDF із `pz4/library/raw/` з обов’язковим підкріпленням кожного твердження дослівною цитатою та маркуванням `[INFERED]`.

Що взято для ланцюжка:

Створено 17 верифікованих карток першоджерел (`Мета`, `Об'єкт та предмет`, `Вхідні дані`, `Вихідні дані`, `Обмеження`, `Висновок`), які стали доказовою базою для аудиту тверджень у [[00_head|pz4/03_validation/00_head.md]] та уточнення метаданих у `pz4/library/00_master_table.md`.

Промпт:

```
ЗАДАЧА
Проаналізуй @[pz4/library/raw/A80_2023_Hu_ACM-SOSP_Pushing-Performance-Isolation-Boundaries.pdf] роботу.
Виділи:
- ## Мета
- ## Об'єкт та предмет
- ## Вхідні данні
- ## Вихідні данні
- ## Омбжеення
- ## Висновок

Копіюй слово в слово (додавай англійські цитати після твердження за допомогою >). Не вигадуй інфомрацію, якщо це вивидена інформація позначай [INFERED]. Кожне своє твредження підкріплюй цитатою.

РЕЗУЛЬТАТ
Заповнений файл [] із переліченими пукнтами.
```

---

> DATE: 2026-12-11
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[09_Final PZ4 Synthesis]], [[06_Triangulated Gap Map]]
> [ABT]

Валідація 11 ключових тверджень із [[06_Triangulated Gap Map]] та [[09_Final PZ4 Synthesis]] (розділи прогалин `GAP-01`–`GAP-03`, ядра рішення, дизайну оцінювання та позиціювання) за цитатними картками у [[00_head|pz4/03_validation/00_head.md]] за шкалою правдивості `0 / 3 / 7` і виправлення виявлених неточностей.

Що взято для ланцюжка:

Із 11 перевірених тверджень **6 отримали оцінку `7`** (повністю підтверджено: `GAP-01`, відкриті виклики `A80`/`A17`, обмеження `A35`/`A53`, ядро рішення та протокол експерименту) і **5 — оцінку `3`** (частково відповідає); усі 5 неточностей виправлено у [[06_Triangulated Gap Map]] та [[09_Final PZ4 Synthesis]].

| Тег(и)                                   | Розділ                                                                        | Виявлена неточність за PDF (`pz4/03_validation/`)                                                                                                                                                                         | Виправлення                                                                                                                            |                                |
| ---------------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ |
| `A80`, `A53`, `A24`, `A17`, `A35`        | `GAP-02` (`Доказ 2`, [[06_Triangulated Gap Map]], [[09_Final PZ4 Synthesis]]) | `A35` критикує точковий предиктор без невизначеності в `ANN` (23.76%) і `SORA` (10.83%), а не в `A24` (batch) чи `A17` (клієнтський HTTP-таймаут із `rttvar`)                                                             | Замінено хибне протиставлення `A24/A17 vs A35` на точне `ANN/SORA vs конформний MPC A35` із коректними обмеженнями `A24` і `A17`       |                                |
| `A53`, `A80`, `A35`, `A26`, `A17`        | `GAP-02` (`Що відомо`, [[06_Triangulated Gap Map]])                           | `A80` звітує `P95` (−54.6%) без скасування; `A53` тестувався також на Java (Elasticsearch, Solr); цифра `77.1–89.6%` стосується лише `A35` (`A26` — Matlab для мережевих вузлів, `A17` — −18% відхилень failure rate SLO) | Розділено кількісні результати `A53`, `A80`, `A35`, `A26` та `A17` відповідно до першоджерел                                           |                                |
| `A82`, `A17`, `A35`, `A66`, `A67`, `A98` | `GAP-03` ([[09_Final PZ4 Synthesis]])                                         | `A66`, `A67`, `A98` — емпіричні бенчмарки, а не контролери; `A17` моделює затримки окремо по кожній сервіс–сервіс взаємодії                                                                                               | Уточнено формулювання: розмежовано глобальний контролер `A35`, per-interaction модель `A17` та емпіричні бенчмарки `A66`, `A67`, `A98` |                                |
| `A26`, `A53`, `A80`, `A35`, `A17`        | `7. Позиціювання і квадрант внеску` ([[09_Final PZ4 Synthesis]])              | `A26` — подієве AIMD-керування допуском/ресурсами мережевих вузлів у Matlab (не пули потоків); `A53` охоплює також Java (Elasticsearch, Solr)                                                                             | Оновлено формулу позиціювання та квадрант внеску в розділі 7 [[09_Final PZ4 Synthesis]]                                                |                                |
| `A108`, `A71`                            | `5. Дизайн оцінювання` ([[09_Final PZ4 Synthesis]])                           | `A108` вимірює `Max RSS`, але не `NMT` (`NMT` — власне JVM-доповнення); `PoolRunner` (`A71`) підтверджено через `A35`                                                                                                     | Зафіксовано уточнення у таблиці валідації [[00_head                                                                                    | pz4/03_validation/00_head.md]] |

Промпт:

```
ЗАДАЧА
Перевір висновок на відповідність до:
-

ВИСНОВОК
"""

"""

РЕЗУЛЬТАТ
Напиши оцінку правдивості твредження 0 (не відповідає), 3(частково відповідає), 7 (відповідає зазначеному). Запиши в таблицю владіації втреджень @pz4/03_validation/00_head.md
```

# ПЗ 5

---

> DATE: 2026-12-14
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[Revision Card]]
> [ABT]

Пряме цитування вихідного стану паспорта теми з ПЗ1 (`pz1/report/body.tex`) для заповнення колонки «Що було» у [[Revision Card]].

Що взято для ланцюжка:

Зафіксовано вихідні формулювання проблеми, gap, RQ, гіпотези, об’єкта/предмета та типу артефакту ПЗ1 для порівняння з ПЗ2–ПЗ4.

Промпт:

```
На основі ПЗ1 в @[pz1/report/body.tex] зроби висновки:
- Проблема
- Основний gap
- RQ
- Гіпотеза
- Об'єкт та прмдемт
- Тип артефакту (Докумет із тестуванням та само автоетсування)

Бери прямі згадки, не виоркмелюй інфомрацію. Лише пряме цитування.

РЕЗУЛЬТАТ
Заповнена колонка "Що було" в таблиці @[pz5/00_init/Revision Card.md] . Старайся робити посилання на джерела за допомогою обсідан
посилань або по `[ТЕГ ДЖЕРЕЛА]`
```

---

> DATE: 2026-12-14
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[Revision Card]]
> [ABT]

Пряме цитування результатів ПЗ2–ПЗ4 (`Final.md`, `09_Final PZ3 Synthesis.md`, `09_Final PZ4 Synthesis.md`) для заповнення колонки «Що показали ПЗ2–ПЗ4» у [[Revision Card]].

Що взято для ланцюжка:

Зафіксовано еволюцію проблеми, прогалин `GAP-01`–`GAP-03`, RQ, гіпотези, предмета та перехід типу артефакту від тесту до механізму адаптивного керування.

Промпт:

```
На основі ПЗ2-ПЗ4 @[pz2/03_syntehis/Final.md] @[pz3/04_notebook_llm/09_Final PZ3 Synthesis.md] @[pz4/02_notebook_llm/09_Final PZ4
Synthesis.md] зроби висновки:
- Проблема
- Основний gap
- RQ
- Гіпотеза
- Об'єкт та прмдемт
- Тип артефакту (Докумет із тестуванням та само автоетсування)

Бери прямі згадки, не виоркмелюй інфомрацію. Лише пряме цитування.

РЕЗУЛЬТАТ
Заповнена колонка "Що показали ПЗ2-ПЗ4" в таблиці @pz5/00_init/Revision Card.md . Старайся робити посилання на джерела за допомогою
обсідан посилань або по `[ТЕГ ДЖЕРЕЛА]`
```

---

> DATE: 2026-12-14
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[mkm/pz7/00_init/Top Relevant Sources]], [[06_Triangulated Gap Map]], [[00_master_table]]
> [ABT]

Відбір найчастіше цитованих джерел із [[06_Triangulated Gap Map]] (разом із роботами щодо `backpressure`/AIMD і кафедральними `D02`, `D03`) у [[mkm/pz7/00_init/Top Relevant Sources]].

Що взято для ланцюжка:

Сформовано опорний реєстр релевантних джерел із метаданими з [[00_master_table]] для побудови постановки проблеми ПЗ5.

Промпт:

```
На основі @[pz4/02_notebook_llm/06_Triangulated Gap Map.md] виділи джерела (тег A<N>), що часто зустрічаються, запиши статистику найпоширеніших згадок. 

Також додай роботи, що досліджують механіми Backpressure (по типу AIMD). 
Враховуй кафедральні джерела (тег D<N>)

Зроби нову таблицю в @[pz5/00_init/Top Relevant Sources.md] за шаблоном. Копіюй значення для кожної згадки тега джерела прямо із @[pz4/library/00_master_table.md] .
```

---

> DATE: 2026-12-14
> gemini-4-neon-medium
> Gemini
> Related: [[Problem Statment]]
> [MB+]

Аудит постановки проблеми за 4 ознаками та опорною прогалиною `GAP-02` у [[01_Problem Statement Auditor]].

Що взято для ланцюжка:

Виявлено приховані рішення, двозначності й відсутність стейкхолдерів; прийняті правки перенесено в `REV 2` файлу [[Problem Statment]].

Промпт:

```
ROLE
Виступай як рецензент наукового журналу з інженерії програмного забезпечення (рівень IEEE TSE / EMSE).

INPUT

Постановка проблеми:
"""
Високонавантажені сервери, що оперують великою кількістю віртуальних потоків та взаємодіють із I/O-bound операціями. Під час пікового навантаження на сервер підвищуються хвостові затримки та збільшується кількість зайнятої пам'яті [A108, A66] через виділення великої кількості додаткових віртуальних потоків через I/O блокування [A66]. В основі якого лежить 2базовий механізм перевантаження системи конкурентними задачами відбувається лавинний еффект, що і спричиняє затримки й сповільнює пропускну здатність серверу [A53, A93, A17]. Сервер повинен викликати механізм захисту для керуванням back-pressure в критичних I/O за допомогою внутрішньо процесної ізоляції [A80], раннього відсіювання [A17] та контроль допуску (admission control) [A93, A26].

Наявні підходи недостатні, бо вони не враховують нативні виклики та розроблені лише для нативних потоків [A35]. Основний корпус досліджує все окремо: дослідження накладних витрат для JNI / FFM [A52, A69]; деградації хвостових затримок та споживання пам'яті при високій кількості віртуальних потоків [A108, A66]. Але не разом, що разом спричиняє ще більший лавинний ефект та вимагає адаптації готових механізмів для обробки віртуальних потоків із нативним кодом. Бо наприклад для GoLang під час виконання CGo існує ізоляція нативних викликів [A70]. А у дослідженні [A67] вказується на потребу гібридного механізму маршрутизації на основі типу роботи між нативними та віртуальними потоками. Також у інших магістерських роботах були використані алгоритми backpressure, що вносять додаткові затримки [M13] й через це висновки є не об’єктивними, а робота із використанням lockfree алгоритму не було створено відвторюваного стенду для перевірок хвотсових затримок, споживання пам'яті й інших метрик [M11].

Основний наслідок нерозв'язаної проблеми це падіння продуктивності високонавантаженого серверу JVM інстантсу в критичні моменти навантаження, що може бути збитковим або неприйнятним.

Невідомо, як саме і за яких умов можна одночасно утримувати достатньо низькі хвостові затримки швидких I/O операцій від нативних викликів під високим навантежнням без роздування пам'яті через збільшення пулу й у висновку зберегти пропускну здатність високою без деградації при нормальому трафікі.
"""

Опорна прогалина (Gap Evidence Card):
"""
- GAP-ID: GAP-02
- Назва: Внутрішньо-JVM ізоляція, backpressure та адаптивне керування конкурентністю для захисту пулу носіїв Virtual Threads від важких нативних/зовнішніх викликів
- Тип: practical / contradictory evidence
- Контекст: Серверні Java-застосунки на віртуальних потоках, що одночасно обслуговують швидкі I/O-запити користувачів та важкі зовнішні/нативні виклики під нестаціонарним або спайковим навантаженням (bursts).
- Що відомо: (1) Таргетоване скасування задач-винуватців (Atropos, A53) ефективно захищає P99 (нормалізована P99 = 1.16×, пропускна здатність 96%) у C/C++, Go та Java-системах (Elasticsearch, Solr), тоді як внутрішньопроцесна ізоляція без скасування (pBox, A80) знижує P95 у середньому на 54.6% у C/C++ системному ПЗ; (2) предиктивне керування класичними пулами потоків із конформним калібруванням і MPC (CloudSafe-TP, A35) знижує порушення P99 SLO на 77.11–89.57% під спайками трафіку, тоді як суміжні механізми — подієвий AIMD (A26 для мережевих вузлів у Matlab, без overprovisioning) та клієнтський SLO-адаптивний HTTP-таймаут (A17, -55% P99 у нормі/коротких сплесках і -18% відхилень failure rate SLO при тривалому перевантаженні) — підтверджують дієвість легковагових зворотних зв’язків на суміжних рівнях.
- Що невідомо: Яким є кількісний компроміс (P99 сусіднього I/O vs Goodput vs Heap/RSS/NMT) між статичним семафорним Bulkhead, виділеним пулом платформних потоків, розширенням пулу носіїв та легким адаптивним регулятором конкурентності (AIMD/конформний лімітер + ранній load shedding) безпосередньо на рівні JVM Virtual Threads при нативному блокуванні.
- Чому важливо: Пряме перенесення «наївних» пулів або ML-регуляторів без запобіжників спричиняє осциляції та порушення SLO (A35), а розширення пулу носіїв роздуває нативну пам'ять (RSS/NMT); легка бібліотека-обгортка потребує обґрунтованого патерну ізоляції й зворотного тиску з мінімальними накладними витратами.
- Доказ 1 [Сигнал A — EXPLICIT]: A80 зазначає, що забезпечення суворої ізоляції продуктивності у великому ПЗ лишається відкритим викликом, а A17 вказує на потребу поєднання адаптивних таймаутів із серверним load shedding і перевірки мережевих перевантажень.
- Доказ 2 [Сигнал B — EXPLICIT / INFERRED]: Первинні роботи прямо суперечать щодо достатності ізоляції без скасування (A80 vs A53: Atropos демонструє, що pBox утримує лише 53.9% пропускної здатності проти 96% та слабко обмежує P99), а також щодо надійності адаптивних контролерів під спайковим/змінним навантаженням: A35 доводить високу частку порушень SLO у точкового предиктора без калібрування невизначеності (ANN — 23.76%) та аналітичного SORA (10.83%) проти 2.48% у конформного MPC, тоді як A24 обмежений лінійною ділянкою для batch-задач із неточною оцінкою помилки, а клієнтський адаптивний таймаут A17 демонструє волатильність темпу при поступовому перевантаженні; у матриці корпусу перетин C4 × C7 дорівнює 0.
- Доказ 3 [Сигнал C — EXPLICIT, 2025–2026]: A35 (2026) реалізовано лише для класичного ThreadPoolExecutor на OpenJDK 17 із зазначенням відкритих питань щодо екстремальних змін навантаження, а A53 (2025) вимагає ручної розмітки точок скасування.
- Яке дослідження може закрити gap: Проєктування легкої Java-бібліотеки-обгортки з адаптивним обмежувачем конкурентності (AIMD / конформний запас + таймаут/backpressure) для важких викликів у Virtual Threads та її порівняння на відтворюваному стенді з 4 бейзлайнами (default ForkJoinPool, статичний Bulkhead, FixedThreadPool, розширений пул носіїв).
- Що спростує gap: Доказ того, що один із відомих статичних або поза-JVM механізмів (напр., просте розширення пулу носіїв чи фіксований семафор) стабільно утримує P99 і RSS у межах SLO під спайками трафіку без адаптації та без деградації сусідніх операцій.
- Confidence: HIGH
"""

TASK
1. Перевір чотири ознаки: розрив «бажане — наявне»; стейкхолдери; чому наявні рішення недостатні; відсутність прихованого рішення.
2. Знайди фрагменти з прихованим рішенням (технологія, метод, інструмент) і запропонуй нейтральні заміни.
3. Знайди твердження без підстав (немає ID джерела або даних).
4. Перевір, чи випливає наукова суперечність з опорної прогалини.
5. Вкажи слова, які можна прочитати двозначно.

RULES
- Не змінюй суть проблеми.
- Не пропонуй власних рішень.
- Не додавай джерел і фактів.

OUTPUT
- Таблиця «Фрагмент | Проблема | Ознака / тип | Пропозиція».
- Оцінка кожної з чотирьох ознак: виконано / частково / ні.
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[03_Root Cause Challenger]], [[Problem Statment]]
> [ABT]

Крок 1 причинно-наслідкового аналізу (побудова категоричного силогізму «вперед/назад»): чому відсутність покласової ізоляції у спільному пулі носіїв унеможливлює одночасний захист швидких I/O-запитів без розширення пулу (`RSS`/`NMT`) або втрати `Goodput`.

Що взято для ланцюжка:

Виведено механізм першої ланки: відсутність покласової ізоляції змішує відмонтовувані операції з невідмонтовуваними нативними викликами в єдиній черзі виконання, що позбавляє прикладний рівень можливості окремо обмежувати конкурентність різних класів навантаження.

Промпт:

```
МЕТА
Пройди по причинно-наслідковому ланцюжку вперед за заданими Причиною та Питанням, побудуй другий категоричний силогізм як Відповідь на Питання до Причини та виконай зворотну перевірку висновку з двох категоричних силогізмів.

КОНТЕКСТ
Загальна проблема: Невідомо, як і за яких умов утримувати P99 швидких I/O-запитів користувачів у межах SLO за наявності нативних викликів під спайковим навантаженням без роздування Heap і нативної пам’яті (RSS/NMT) через розширення пулу носіїв та зі збереженням пропускної здатності на штатному трафіку.

ВХІДНІ ДАНІ
Причина: Відсутність покласової ізоляції у спільному пулі носіїв
Питання: Чому на рівні застосунку їх не розділяють до потрапляння в пул носіїв?

БУДОВА КАТЕГОРИЧНОГО СИЛОГІЗМУ
Перший засновок: [M] — [P]
Другий засновок: [S] — [M]
Висновок: [S] — [P]

Терміни:
[S] — менший термін (суб'єкт висновку)
[M] — середній термін
[P] — більший термін (предикат висновку)

Приклад:
Перший засновок: Усі планети [M] світять відбитим світлом [P].
Другий засновок: Земля [S] є планетою [M].
Висновок: Земля [S] світить відбитим світлом [P].

ПОСЛІДОВНІСТЬ ДІЙ

1. Проаналізуй Загальну проблему, Причину та Питання.
2. Виділи з Причини середній термін [M], більший термін [P] (предикат висновку) та менший термін [S] (суб'єкт висновку).
3. Сформулюй одну Відповідь на Питання до Причини у вигляді другого категоричного силогізму.
4. Переформулюй Питання у логічну Зв'язку з питання без зміни змісту.
5. Виконай зворотну перевірку висновку з двох категоричних силогізмів за схемою: [Відповідь]. Отже, [Зв'язка з питання] [Причина].
6. Розстав мітки [S], [M], [P] у кожному твердженні блоків ВПЕРЕД та НАЗАД і перевір дотримання всіх правил.
7. Не копіюй питання в [Відповідь] ні в якому випадку.
   
ПРАВИЛА

8. Більший термін [P] (предикат висновку) за обсягом завжди більший за менший термін [S] (суб'єкт висновку).
9. Менший термін [S] (суб'єкт висновку) завжди міститься у другому засновку.
10. Більший термін [P] (предикат висновку) завжди міститься у першому засновку.
11. Наводь лише одну Відповідь (одну причину).
12. Не використовуй у Відповіді сполучники "та", "і", "й".
13. Не перефразовуй Причину — використовуй її дослівно.
14. Обов'язково виконуй зворотну перевірку висновку з двох категоричних силогізмів у блоці НАЗАД.
15. Додай мітки [S], [M], [P] до кожного твердження у блоках ВПЕРЕД та НАЗАД.

ФОРМАТ ВІДПОВІДІ
ВПЕРЕД
Бо, [Відповідь]

НАЗАД
[Відповідь]. Отже, [Зв'язка з питання] [Причина].

ВПЕРЕД (без побудови категоричного силогізму, просто відповідь на питання "Чому, ... ?" витягнута із категоричного силогізму)
Бо, [Відповідь без тегів]
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[03_Root Cause Challenger]], [[Problem Statment]]
> [ABT]

Крок 2 причинно-наслідкового аналізу (категоричний силогізм «вперед/назад»): чому різнорідні запити не розділяють на рівні застосунку до потрапляння в пул носіїв.

Що взято для ланцюжка:

Зафіксовано перехід до рівня моделі обробки: відсутність покласової ізоляції спирається на уніфіковану модель виконання запитів без попереднього розпізнавання типу блокування, що зумовлює подання різнорідних задач без розмежування на рівні застосунку.

Промпт:

```
[За шаблоном категоричного силогізму з Кроку 1]

ВХІДНІ ДАНІ
Причина: Відсутність покласової ізоляції у спільному пулі носіїв
Питання: Чому на рівні застосунку їх не розділяють до потрапляння в пул носіїв?
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[03_Root Cause Challenger]], [[Problem Statment]]
> [ABT]

Крок 3 причинно-наслідкового аналізу (категоричний силогізм «вперед/назад»): чому на точці входу запиту в JVM-сервер неможливо наперед визначити, чи призведе його виконання до тривалого нативного блокування.

Що взято для ланцюжка:

Сформульовано причину динамічної невизначеності: маршрут виконання вхідного запиту в новому віртуальному потоці залежить від динамічних вхідних даних або поточного стану зовнішніх систем, що унеможливлює завчасне виявлення тривалого нативного блокування до початку обробки.

Промпт:

```
[За шаблоном категоричного силогізму з Кроку 1]

ВХІДНІ ДАНІ
Причина: Бо стандартна модель обробки запитів (thread-per-request) у JVM-серверах запускає кожен вхідний запит у новому віртуальному потоці до того, як стає відомо, чи викличе він блокувальний нативний код углибині бізнес-логіки
Питання: Чому на момент входу запиту в сервер неможливо наперед визначити, чи призведе його виконання до тривалого нативного блокування?
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[03_Root Cause Challenger]], [[Problem Statment]]
> [ABT]

Крок 4 причинно-наслідкового аналізу (категоричний силогізм «вперед/назад»): чому масове виникнення нативних викликів під час спайку призводить до голодування швидких I/O-запитів у спільному пулі носіїв.

Що взято для ланцюжка:

Виведено механізм голодування пулу носіїв: необмежене масове виконання нативних викликів під час спайку призводить до примусового утримання обмежених потоків-носіїв невідмонтовуваними нативними кадрами до завершення операції, вичерпуючи вільні носії для інших легковагових задач.

Промпт:

```
[За шаблоном категоричного силогізму з Кроку 1]

ВХІДНІ ДАНІ
Причина: Бо, маршрут виконання вхідного запиту в новому віртуальному потоці залежить від динамічних вхідних даних або поточного стану зовнішніх систем, що унеможливлює завчасне виявлення тривалого нативного блокування до початку обробки.
Питання: За умови, що звернення до нативного коду стає відомим лише під час виконання запиту, чому масове виникнення таких викликів під час спайку призводить до голодування швидких I/O-запитів у спільному пулі носіїв?
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[03_Root Cause Challenger]], [[Problem Statment]]
> [ABT]

Крок 5 причинно-наслідкового аналізу (категоричний силогізм «вперед/назад»): чому під час спайку кількість одночасних нативних викликів залишається необмеженою або неузгодженою з поточним станом навантаження.

Що взято для ланцюжка:

Зафіксовано відсутність контуру зворотного зв’язку на нативній межі: пряме звернення віртуальних потоків до нативних функцій `JNI`/`FFM` без проміжного адаптивного регулятора означає відсутність замкненого контуру контролю допуску за покласовими метриками навантаження.

Промпт:

```
[За шаблоном категоричного силогізму з Кроку 1]

ВХІДНІ ДАНІ
Причина: Бо, необмежене масове виконання нативних викликів під час спайку в межах спільного пулу носіїв призводить до примусового утримання обмежених потоків-носіїв невідмонтовуваними нативними кадрами до завершення операції, що спричиняє вичерпання вільних носіїв для планування інших готових до виконання легковагових задач.
Питання: За умови, що нативні кадри утримують потоки-носії спільного пулу до завершення, чому під час спайку кількість одночасних нативних викликів, які отримують доступ до виконання, залишається необмеженою (або не узгодженою з поточним станом навантаження)?
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[03_Root Cause Challenger]], [[Problem Statment]]
> [ABT]

Крок 6 причинно-наслідкового аналізу (категоричний силогізм «вперед/назад»): чому просте фіксоване обмеження кількості нативних викликів на межі `JNI`/`FFM` не здатне одночасно утримувати `P99` під спайками та `Goodput` на штатному трафіку.

Що взято для ланцюжка:

Доведено кореневу причину потреби в адаптивному керуванні: просте фіксоване обмеження характеризується нездатністю статичного порога змінюватися відповідно до нестаціонарного профілю навантаження або змінної тривалості операцій, що унеможливлює одночасне дотримання `P99` під спайками без надмірного обмеження `Goodput` у штатному режимі.

Промпт:

```
[За шаблоном категоричного силогізму з Кроку 1]

ВХІДНІ ДАНІ
Причина: Бо на межі виклику JNI/FFM із віртуального потоку запуск нативної операції відбувається як звичайний прямий синхронний виклик без урахування поточної завантаженості пулу носіїв, тому кількість одночасних нативних операцій масштабується прямо пропорційно до вхідного спайку незалежно від фактичної доступності ресурсів
Питання: За умови, що нативні виклики масштабуються пропорційно до вхідного спайку, чому просте фіксоване обмеження їхньої кількості на межі виклику не утримує одночасно P99 під спайками та Goodput на штатному трафіку?
```

---

> DATE: 2026-12-14
> gemini-4-neon-high
> Gemini
> Related: [[Problem Statment]], [[02_Техніка 5 чому]]
> [MB+]

Критична перевірка причинно-наслідкового ланцюжка та пошук альтернативних гіпотез деградації у [[03_Root Cause Challenger]].

Що взято для ланцюжка:

Виділено конкуруючі причини (позапулова контенція, лаг спостережуваності) для декомпозиції в `RQ1`.

Промпт:

```
ROLE
Виступай як фасилітатор аналізу кореневих причин, який не погоджується легко.
INPUT
Центральна проблема: 
Невідомо, як і за яких умов утримувати P99 швидких I/O-запитів користувачів у межах SLO за наявності нативних викликів під спайковим навантаженням без роздування Heap і нативної пам’яті (RSS/NMT) через розширення пулу носіїв та зі збереженням пропускної здатності на штатному трафіку.

Мої причини першого рівня:
- Нативний пініг досі присутній в віртуальних потоках
- Відсутність покласової ізоляції у спільному пулі носіїв
- Статичне обмеження не утримує баланс P99 і Goodput
- Додавання платформних потоків роздуває пам'ять і не масштабується понад ядра

Мій ланцюжок «5 чому»:

Ланцюжок 1 (Причина: Відсутність покласової ізоляції у спільному пулі носіїв):
1. Чому на рівні застосунку їх не розділяють до потрапляння в пул носіїв?
   → Бо стандартна модель обробки запитів (thread-per-request) у JVM-серверах запускає кожен вхідний запит у новому віртуальному потоці до того, як стає відомо, чи викличе він блокувальний нативний код углибині бізнес-логіки.
2. Чому на момент входу запиту в сервер неможливо наперед визначити, чи призведе його виконання до тривалого нативного блокування?
   → Бо маршрут виконання вхідного запиту в новому віртуальному потоці залежить від динамічних вхідних даних або поточного стану зовнішніх систем, що унеможливлює завчасне виявлення тривалого нативного блокування до початку обробки.
3. За умови, що звернення до нативного коду стає відомим лише під час виконання запиту, чому масове виникнення таких викликів під час спайку призводить до голодування швидких I/O-запитів у спільному пулі носіїв?
   → Бо необмежене масове виконання нативних викликів під час спайку в межах спільного пулу носіїв призводить до примусового утримання обмежених потоків-носіїв невідмонтовуваними нативними кадрами до завершення операції, що спричиняє вичерпання вільних носіїв для планування інших готових до виконання легковагових задач.
4. За умови, що нативні кадри утримують потоки-носії спільного пулу до завершення, чому під час спайку кількість одночасних нативних викликів, які отримують доступ до виконання, залишається необмеженою (або не узгодженою з поточним станом навантаження)?
   → Бо пряме звернення віртуальних потоків до нативних функцій JNI/FFM без проміжного адаптивного регулятора означає відсутність на межі виклику замкненого контуру контролю допуску зі зворотним зв’язком за покласовими метриками навантаження, що зумовлює безконтрольний допуск довільної кількості одночасних операцій незалежно від поточного стану ресурсів.
5. За умови, що нативні виклики масштабуються пропорційно до вхідного спайку, чому просте фіксоване обмеження їхньої кількості на межі виклику не утримує одночасно P99 під спайками та Goodput на штатному трафіку?
   → Через нестаціонарний профіль навантаження та змінну тривалість нативних блокувань на межі JNI/FFM єдине константне обмеження конкурентності невідворотньо створює конфлікт: поріг, достатній для захисту пулу носіїв під час спайків (P99), штучно обмежує корисну пропускну здатність (Goodput) у штатному режимі, а поріг під штатний режим допускає вичерпання носіїв під спайками.

Мої HMW:
1. Занадто вузький (інженерний)
Як ми могли б реалізувати Java-обгортку на базі фіксованого Semaphore і таймауту очікування перед викликами JNI, щоб розробники конкретного сервісу могли обмежити кількість одночасних нативних операцій, попри блокування потоків-носіїв у ForkJoinPool?

2. Базовий (оптимальний для магістерської роботи)
Як ми могли б керувати допуском нативних викликів (JNI/FFM) на межі їх виконання у віртуальних потоках JVM, щоб розробники й оператори високонавантажених сервісів могли забезпечувати користувачам дотримання P99 SLO для швидких I/O-запитів і збереження корисної пропускної здатності (Goodput) без роздування Heap/RSS/NMT, попри нестаціонарне спайкове навантаження, змінну тривалість нативних блокувань і незмінний механізм пінінгу потоків-носіїв?

3. Занадто широкий (на три дисертації)
Як ми могли б перепроєктувати модель виконання JVM та взаємодію з ядром ОС, щоб усі розробники серверного ПЗ на Java повністю позбулися проблеми блокування потоків і деградації хвостових затримок для будь-яких нативних та I/O-навантажень, попри обмеження нативного стеку ОС та апаратного паралелізму?

TASK
1. Для кожного кроку «чому» вкажи, чи є він причиною, симптомом
   чи переформулюванням попереднього кроку.
2. Запропонуй 2–3 альтернативні причини першого рівня, яких немає в моєму
   списку (позначай як ГІПОТЕЗИ, а не факти).
3. Визнач, на яку з причин може реально вплинути магістерський артефакт
   за 6–9 місяців.
4. Оціни мої HMW: який надто вузький (інженерне завдання),
   який надто широкий.
RULES
Не вигадуй даних і джерел. Не пропонуй рішень.
OUTPUT
Таблиця «Крок | Оцінка | Коментар» + список альтернативних причин +
рекомендація щодо базового HMW.
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[06_Triangulated Gap Map]], [[09_Final PZ4 Synthesis]], [[03_Root Cause Challenger]]
> [ABT]

Формулювання `RQ1`–`RQ3`, перевірка за 6-пунктним тестом якості та побудова гіпотез `H1`–`H3` з порогами у [[04_RQ & Hypothesis Examiner]].

Що взято для ланцюжка:

Отримано базові `RQ1`–`RQ3`, гіпотези `H1`–`H3` (`H0`) і практичне значення для 2 груп стейкхолдерів.

Промпт:

```
ЗАДАЧА
сформуй 3 дослідниціькі гіпотези за такими правилами на основі із @[pz4/02_notebook_llm/06_Triangulated Gap Map.md]
@[pz4/02_notebook_llm/09_Final PZ4 Synthesis.md]

RQ1 — описове або причинно-наслідкове: уточнює проблему на даних;
RQ2 — конструктивне: як побудувати артефакт;
RQ3 — оцінне або порівняльне: наскільки артефакт кращий за базову лінію і за яких умов.
Тест якості RQ (усі шість пунктів «так»):
☐ на питання не можна відповісти пошуком у літературі;
☐ відповідь не є «так / ні» без пояснення механізму;
☐ питання не містить назви рішення, якщо воно не конструктивне;
☐ для питання є метод і дані в межах 6–9 місяців;
☐ разом усі RQ закривають проблему;
☐ жодне RQ не дублює інше.

Вимоги:
- 1 гіпотеза з порогом з академічної та депортаменту із літератури @[pz4/library/00_master_table.md]
- практичне значення для двох груп стейкхолдерів: архітекторів високонавантжених JVM та розробників фреймворків

РЕЗУЛЬТАТ
Шаблон гіпотези:
«H1: у [умовах / контексті] застосування [артефакту] [зменшує / збільшує] [метрику] порівняно з [базовою лінією] щонайменше на [поріг].
H0: різниця за [метрикою] між [артефактом] і [базовою лінією] відсутня або менша за [поріг].
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[04_RQ & Hypothesis Examiner]]
> [MB+]

Сліпа зворотна перевірка (`BRC-1`) формулювань `RQ1`–`RQ3` без контексту у [[05_BRC-1_Blind Reverse Check]].

Що взято для ланцюжка:

Збіг із постановкою — «так»; виявлено 11 інженерних неоднозначностей у `RQ1`–`RQ3` для порівняння в [[mkm/pz5/01_llm/old/06_]].

Промпт:

```
Нижче наведено дослідницькі питання магістерської роботи з інженерії
програмного забезпечення:

- **RQ1 (описове / причинно-наслідкове):** Як змінюються покласові хвостові затримки ($P_{95}$, $P_{99}$) швидких сокетних I/O-запитів та споживання пам’яті (`Heap`, `Max RSS`, `NMT`) у віртуальних потоках JVM (`JDK 21` проти `JDK 25`) під спайковим навантаженням нативних викликів (`JNI`, `Panama FFM`, *upcalls*), і яка частка цієї деградації зумовлена саме закріпленням потоків-носіїв порівняно з контенцією поза пулом носіїв (насичення CPU, паузи GC/safepoints, системні блокування ОС) та лагом спостережуваності?
- **RQ2 (конструктивне):** Як спроєктувати в межах одного процесу JVM (без модифікації рантайму чи ОС) метод покласової ізоляції та легкий адаптивний регулятор конкурентності з покласовим зворотним зв’язком (на базі подієвого AIMD / конформного запасу, раннього *backpressure* й *lock-free* координації), щоб обмежувати нативні виклики під спайками без осциляцій, деградації штатного трафіку та повного голодування нативного класу?
- **RQ3 (оцінне / порівняльне):** Наскільки розроблений метод і Java-бібліотека-обгортка перевершують базові стратегії (`default ForkJoinPool`, статичний семафорний Bulkhead, виділений `FixedThreadPool`, розширений пул носіїв) за багатовимірним компромісом *(покласова `P99` швидкого I/O vs `Goodput` vs `Heap`/`Max RSS`/`NMT`)*, і за яких меж параметрів навантаження (тривалість нативного блокування, частка нативних запитів, тип спайку, `G1GC` проти `ZGC`, `JDK 21` проти `JDK 25`) ця перевага зберігається або нівелюється?


1. Відтвори наукову проблему, яку розв'язує дослідження (3–4 речення).
2. Назви стейкхолдерів, для яких вона важлива.
3. Опиши, який результат очікується наприкінці роботи.
4. Вкажи слова в питаннях, які ти зрозумів неоднозначно.
   
   
Запиши резултата в @pz5/01_llm/05_BRC-1_Blind Reverse Check.md
```

---

> DATE: 2026-12-15
> Auto-Thinking
> ChatGPT
> Related: [[04_RQ & Hypothesis Examiner]]
> [MB]

Сліпа зворотна перевірка (`BRC-2`) формулювань `RQ1`–`RQ3` без контексту у [[05_BRC-2_Blind Reverse Check]].

Що взято для ланцюжка:

Збіг із постановкою — «частково»; виділено 16 неоднозначностей (топ-4 методологічні) для порівняння в [[mkm/pz5/01_llm/old/06_]].

Промпт:

```
Нижче наведено дослідницькі питання магістерської роботи з інженерії
програмного забезпечення:

- **RQ1 (описове / причинно-наслідкове):** Як змінюються покласові хвостові затримки ($P_{95}$, $P_{99}$) швидких сокетних I/O-запитів та споживання пам’яті (`Heap`, `Max RSS`, `NMT`) у віртуальних потоках JVM (`JDK 21` проти `JDK 25`) під спайковим навантаженням нативних викликів (`JNI`, `Panama FFM`, *upcalls*), і яка частка цієї деградації зумовлена саме закріпленням потоків-носіїв порівняно з контенцією поза пулом носіїв (насичення CPU, паузи GC/safepoints, системні блокування ОС) та лагом спостережуваності?
- **RQ2 (конструктивне):** Як спроєктувати в межах одного процесу JVM (без модифікації рантайму чи ОС) метод покласової ізоляції та легкий адаптивний регулятор конкурентності з покласовим зворотним зв’язком (на базі подієвого AIMD / конформного запасу, раннього *backpressure* й *lock-free* координації), щоб обмежувати нативні виклики під спайками без осциляцій, деградації штатного трафіку та повного голодування нативного класу?
- **RQ3 (оцінне / порівняльне):** Наскільки розроблений метод і Java-бібліотека-обгортка перевершують базові стратегії (`default ForkJoinPool`, статичний семафорний Bulkhead, виділений `FixedThreadPool`, розширений пул носіїв) за багатовимірним компромісом *(покласова `P99` швидкого I/O vs `Goodput` vs `Heap`/`Max RSS`/`NMT`)*, і за яких меж параметрів навантаження (тривалість нативного блокування, частка нативних запитів, тип спайку, `G1GC` проти `ZGC`, `JDK 21` проти `JDK 25`) ця перевага зберігається або нівелюється?


1. Відтвори наукову проблему, яку розв'язує дослідження (3–4 речення).
2. Назви стейкхолдерів, для яких вона важлива.
3. Опиши, який результат очікується наприкінці роботи.
4. Вкажи слова в питаннях, які ти зрозумів неоднозначно.
```

---

> DATE: 2026-12-15
> antigravity-claue-opus-5.5-medium
> Claude / CLI
> Related: [[04_RQ & Hypothesis Examiner]]
> [MB+]

Сліпа зворотна перевірка (`BRC-3`) формулювань `RQ1`–`RQ3` без контексту у [[05_BRC-3_Blind Reverse Check]].

Що взято для ланцюжка:

Збіг із постановкою — «так»; виявлено 18 неоднозначностей (зокрема `JEP 491`, Парето-домінування, критерій легкості) для [[mkm/pz5/01_llm/old/06_]].

Промпт:

```
Нижче наведено дослідницькі питання магістерської роботи з інженерії
програмного забезпечення:

- **RQ1 (описове / причинно-наслідкове):** Як змінюються покласові хвостові затримки ($P_{95}$, $P_{99}$) швидких сокетних I/O-запитів та споживання пам’яті (`Heap`, `Max RSS`, `NMT`) у віртуальних потоках JVM (`JDK 21` проти `JDK 25`) під спайковим навантаженням нативних викликів (`JNI`, `Panama FFM`, *upcalls*), і яка частка цієї деградації зумовлена саме закріпленням потоків-носіїв порівняно з контенцією поза пулом носіїв (насичення CPU, паузи GC/safepoints, системні блокування ОС) та лагом спостережуваності?
- **RQ2 (конструктивне):** Як спроєктувати в межах одного процесу JVM (без модифікації рантайму чи ОС) метод покласової ізоляції та легкий адаптивний регулятор конкурентності з покласовим зворотним зв’язком (на базі подієвого AIMD / конформного запасу, раннього *backpressure* й *lock-free* координації), щоб обмежувати нативні виклики під спайками без осциляцій, деградації штатного трафіку та повного голодування нативного класу?
- **RQ3 (оцінне / порівняльне):** Наскільки розроблений метод і Java-бібліотека-обгортка перевершують базові стратегії (`default ForkJoinPool`, статичний семафорний Bulkhead, виділений `FixedThreadPool`, розширений пул носіїв) за багатовимірним компромісом *(покласова `P99` швидкого I/O vs `Goodput` vs `Heap`/`Max RSS`/`NMT`)*, і за яких меж параметрів навантаження (тривалість нативного блокування, частка нативних запитів, тип спайку, `G1GC` проти `ZGC`, `JDK 21` проти `JDK 25`) ця перевага зберігається або нівелюється?

1. Відтвори наукову проблему, яку розв'язує дослідження (3–4 речення).
2. Назви стейкхолдерів, для яких вона важлива.
3. Опиши, який результат очікується наприкінці роботи.
4. Вкажи слова в питаннях, які ти зрозумів неоднозначно.

Запиши резултата в @pz5/01_llm/05_BRC-3_Blind Reverse Check.md
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[05_BRC-1_Blind Reverse Check]], [[05_BRC-2_Blind Reverse Check]], [[05_BRC-3_Blind Reverse Check]], [[mkm/pz5/01_llm/old/06_]]
> [ABT]

Порівняння результатів сліпої зворотної перевірки (`Blind Reverse Check`) трьох моделей — Gemini (`BRC-1`), ChatGPT (`BRC-2`) та Claude (`BRC-3`) — у [[mkm/pz5/01_llm/old/06_]] для перевірки однозначності формулювань `RQ1`–`RQ3` та їх відповідності авторській постановці проблеми (`[[Problem Statment]]`, `[[04_RQ & Hypothesis Examiner]]`).

Що взято для ланцюжка:

Зафіксовано високий збіг реконструкцій з авторською постановкою (2 «так» — Gemini, Claude; 1 «частково» — ChatGPT) та виділено 8 консенсусних неоднозначностей (`3/3` моделей) для точкового уточнення `RQ1`–`RQ3`.

| Модель | Реконструкція | Збіг з моєю постановкою (так / частково / ні) | Що змінено в RQ |
| --- | --- | --- | --- |
| **Gemini** (`gemini-4-neon-medium`, [[05_BRC-1_Blind Reverse Check\|BRC-1]]) | Чітко відтворює ядро проблеми: спайкові нативні виклики (`JNI`, `Panama FFM`, *upcalls*) у віртуальних потоках `JDK 21`–`25` погіршують $P_{95}/P_{99}$ швидкого сокетного I/O та роздувають `Heap`/`Max RSS`/`NMT`; важко відокремити *carrier pinning* від позапулової контенції та лагу спостережуваності; 4 базові стратегії не утримують багатовимірний компроміс; потрібен прикладний адаптивний регулятор у межах одного процесу JVM. Точно відтворює 4 компоненти результату та всі ключові групи стейкхолдерів (включно з FinOps / контейнерами та OpenJDK). | **так** | **RQ1:** уточнити значення «лагу спостережуваності» (затримка телеметрії / *coordinated omission* vs лаг контуру регулятора) і «системних блокувань ОС». **RQ2:** явно визначити 2 класи («швидкий I/O» vs «нативний»), замінити «штатний трафік» на «швидкі сокетні I/O-запити», розвести `/` у «подієвий AIMD / конформний запас», конкретизувати «ранній *backpressure*» (*admission control / fail-fast*) і критерії «без осциляцій» та «повне голодування». **RQ3:** уточнити покласовий `Goodput` (у межах SLO) і значення «розширений пул носіїв» (`maxPoolSize`). |
| **ChatGPT** (`Auto-Thinking`, [[05_BRC-2_Blind Reverse Check\|BRC-2]]) | Коректно відтворює загальний ланцюжок `RQ1 → RQ2 → RQ3`, 4 компоненти результату та стейкхолдерів, однак формулює проблему обережно й абстрактно («може спричиняти», «не завжди очевидні», «не обов’язково забезпечують»). Не розкриває конкретний механізм вичерпання пулу носіїв, не прив’язує компроміс пам’яті (`Max RSS`/`NMT`) до розширення пулу й не виділяє контейнерний/FinOps аспект. Натомість дає структуровану таблицю з 16 неоднозначностей і топ-4 пріоритетні уточнення. | **частково** | **RQ1:** задати поріг «швидких сокетних I/O-запитів», уточнити метод відокремлення внеску *pinning* від CPU/GC/ОС. **RQ2:** операціоналізувати «конформний запас» (*conformal prediction*), уточнити межу «*lock-free* координації» (критичний шлях регулятора) і допустимий поріг деградації штатного трафіку. **RQ3:** формалізувати правило переваги в багатовимірному компромісі (Парето / пороги з `H1`–`H3`) та критерій межі, де перевага нівелюється. |
| **Claude** (`antigravity-claue-opus-5.5-medium`, [[05_BRC-3_Blind Reverse Check\|BRC-3]]) | Найглибше відтворює причинно-наслідковий механізм проблеми: неможливість відмонтування нативних кадрів, вичерпання малого пулу носіїв ($\approx$ кількість ядер), блокування непов’язаних швидких I/O-запитів у черзі планувальника, потребу декомпозиції причин і ціну 4 базових стратегій у пам’яті чи ручному тюнінгу. Єдина модель, що явно реконструювала відтворюваний стенд, фронт Парето та контекст `JEP 491` (`JDK 21` vs `JDK 25`). Виявила найбільше неоднозначностей (18 пунктів). | **так** | **RQ1:** уточнити метод атрибуції частки деградації (факторна ізоляція, неадитивність) і цілеспрямованість порівняння `JDK 21` vs `JDK 25` (`JEP 491`). **RQ2:** задати критерій «легкості» регулятора (накладні витрати CPU/пам’яті/затримки) та уточнити обмеження «в межах одного процесу JVM» (чи дозволені системні властивості/`-XX` для бейзлайнів). **RQ3:** конкретизувати «тип спайку» (step, burst, періодичний) і статистичний критерій «нівелювання» переваги. |

Промпт:

```
ЗАДАЧА
Порівняй між собою:
- @[pz5/01_llm/05_BRC-1_Blind Reverse Check.md] 
- @[pz5/01_llm/05_BRC-2_Blind Reverse Check.md]
- @[pz5/01_llm/05_BRC-3_Blind Reverse Check.md]

Порівняй реконструкції між собою та знайди ключові відмінності.

РЕЗУЛЬТАТ
Створи таблицю в @[pz5/01_llm/06_.md] : Модель | Реконструкція | Збіг з моєю постановкою (так / частково / ні) | Що змінено в RQ.
Додай цю таблицю у @[Research Log.md] зі збреженням формату попередніх записів.
```

---

> DATE: 2026-12-15
> gemini-4-neon-high
> Gemini
> Related: [[mkm/pz5/01_llm/old/06_]], [[mkm/pz5/00_init/Strategy]]
> [MB]

Порівняння 3 дослідницьких стратегій (С1–С3), відображення `RQ1`–`RQ3` на кроки DSRM та аналіз обмежень за рамкою ABC у [[07_Research Strategy Advisor]].

Що взято для ланцюжка:

Обрано стратегію `DSRM + С1` (лабораторний експеримент/бенчмаркінг) і зафіксовано вибір та обмеження ABC у [[mkm/pz5/00_init/Strategy]].

Промпт:

```
ROLE
Виступай як методолог досліджень у програмній інженерії, що знає
конструктивний дослідницький підхід, DSRM (Peffers et al., 2007),
Action Design Research, емпіричні стандарти ACM SIGSOFT і рамку ABC
(Stol, Fitzgerald).
INPUT
Проблема: Невідомо, як і за яких умов утримувати P99 швидких I/O-запитів користувачів у межах SLO за наявності нативних викликів під спайковим навантаженням без роздування Heap і нативної пам’яті (RSS/NMT) через розширення пулу носіїв та зі збереженням пропускної здатності на штатному трафіку.

RQ і гіпотези:
- **RQ1 (описове / причинно-наслідкове):** Як змінюються покласові хвостові затримки ($P_{95}$, $P_{99}$) класу швидких сокетних I/O-запитів та споживання пам’яті (`Heap`, `Max RSS`, `NMT`) у віртуальних потоках JVM (`JDK 21` проти `JDK 25` після усунення *monitor pinning* за `JEP 491`) під спайковим навантаженням класу блокуючих нативних викликів (`JNI`, `Panama FFM`, *upcalls*), і який внесок у цю деградацію (визначений через факторну ізоляцію в контрольованих режимах) має саме закріплення потоків-носіїв порівняно з контенцією поза пулом носіїв (насичення CPU, паузи GC/safepoints, системні блокування ОС — `futex`, *syscalls*, `cgroups`) та лагом спостережуваності (затримка JFR-телеметрії та *coordinated omission*)?
- **RQ2 (конструктивне):** Як спроєктувати в межах стандартного процесу JVM (без модифікації рантайму, JVM-агентів чи ОС) метод покласової ізоляції між швидким сокетним I/O та нативними викликами і легкий (з мінімальними накладними витратами CPU/пам’яті/затримки на критичному шляху) адаптивний регулятор конкурентності з покласовим зворотним зв’язком — на базі поєднання подієвого AIMD (за перевищенням затримки/черги) та конформного запасу (*conformal prediction*), раннього *backpressure* (*admission control / fail-fast* до входу в нативний виклик) і *lock-free* координації — щоб обмежувати нативні виклики під спайками без незгасаючих осциляцій великої амплітуди, деградації швидкого сокетного I/O (у штатному й спайковому режимах) та повного голодування нативного класу (зі збереженням мінімальної квоти обслуговування / балансу відмов $V_L / V_{zah}$)?
- **RQ3 (оцінне / порівняльне):** Наскільки розроблений метод і Java-бібліотека-обгортка перевершують (за Парето-домінуванням) базові стратегії (`default ForkJoinPool`, статичний семафорний Bulkhead, виділений `FixedThreadPool`, статично розширений пул носіїв `jdk.virtualThreadScheduler.maxPoolSize`) у багатовимірному компромісі *(покласова `P99` швидкого I/O vs покласовий `Goodput` у межах SLO vs `Heap`/`Max RSS`/`NMT`)*, і за яких меж параметрів навантаження (тривалість нативного блокування, частка нативних запитів, тип спайку — ступінчастий *step*, імпульсний *burst*, періодичний — `G1GC` проти `ZGC`, `JDK 21` проти `JDK 25`) ця перевага залишається статистично й практично значущою або нівелюється?

Тип артефакту (з ПЗ4, Kernel Theories): Складений артефакт DSR — **Метод (`Method`)** покласової ізоляції та адаптивного керування конкурентністю нативних викликів + **Інстанціація (`Instantiation`)** у вигляді легкої Java-бібліотеки-обгортки для JVM Virtual Threads (`JDK 21`–`25`), доповнені **оцінною інстанціацією (`Benchmark / Testbed`)** — відтворюваним стендом (`cgroups + CPU pinning`, `JFR`, `NMT`, `eBPF`) для порівняння з 4 бейзлайнами. Квадрант внеску (Gregor & Hevner): **Exaptation** з елементами **Improvement**. Kernel Theories: замкнена СМО `M/M/1` + CTMC для межі конкурентності планувальника (`A27`), перемикальна модель дискретних подій із подієвим AIMD (`A26`), конформне калібрування верхньої межі `P99` і штраф за осциляції (`A35`), модель змішаного розподілу затримок / *composition masking* (`A82`), багатоканальна СМО з покласовим розділенням черг і балансом відмов $V_L/V_{zah}$ (`D02`), нестаціонарна модель вимірювань JVM (`A43`).

Доступ до даних, учасників, організацій: Прямого доступу до промислових організацій, живого продакшен-трафіку або вибірки учасників (респондентів) для опитувань чи польових кейс-стаді немає (індивідуальна магістерська робота, бюджет часу — 6 місяців по ~4 год/день). Є повний доступ до власної bare-metal робочої станції (`Intel Core i5-10400F`, 6 фізичних ядер із вимкненим SMT — 4 ядра закріплено через `taskset`/`cgroups` під SUT JVM, 2 ядра під генератор навантаження, телеметрію й ОС; `32 GB DDR4 RAM`, `Arch Linux`, без контейнеризації) та відкритого стеку (`OpenJDK 21 LTS`, `OpenJDK 25 LTS`, `GCC/Clang`, `Maven`, `JMH`, `HdrHistogram`, `JFR`, `NMT`, `async-profiler`, `perf`, `eBPF`/`bpftrace`). Дані формуються через контрольований відтворюваний експериментальний стенд (змішане навантаження: швидкий сокетний I/O + реальні C/C++ нативні виклики через `JNI`/`Panama FFM` та *upcalls*) з опорою на відкриті патерни навантаження (`FCoral`, `PoolRunner`, `DaCapo`).
TASK
1. Порівняй 2–3 придатні стратегії: що кожна дасть, чого вимагає,
   які ризики має для моєї теми.
2. Для обраної мною стратегії [ВКАЖІТЬ] відобрази кожне RQ на крок DSRM
   (або на етап обраної емпіричної стратегії).
3. За рамкою ABC визнач, чим дослідження жертвує
   (узагальнюваність / точність / реалістичність), і як це записати
   в обмеження.
RULES
Не обирай стратегію за мене. Не посилайся на джерела, яких я не надав,
крім названих у ROLE.
OUTPUT
Таблиця порівняння стратегій + таблиця «RQ | крок DSRM / етап |
що потрібно» + абзац обмежень.
```

---

> DATE: 2026-12-15
> Auto
> Notebook LLM
> Related: [[Problem Statment]]
> [MB]

Виділення 5 тенденцій розвитку предметної області з даними, рушіями й горизонтом (`EXPLICIT`/`INFERRED`) у [[08_Forecast Evidence Builder]].

Що взято для ланцюжка:

Підтверджено актуальність проблеми у `2022–2026` рр. для вступу й обґрунтування теми.

Промпт:

```
Використовуй лише джерела цього блокнота.
Моя тема і проблема — у «00_Чернетки ПЗ5».
1. Знайди в джерелах 3–5 тенденцій розвитку предметної області,
   що стосуються моєї проблеми. Для кожної: що змінюється, з якими
   даними (числа, роки), ID джерел.
2. Для кожної тенденції вкажи рушій (чому змінюється), якщо джерела
   його називають; якщо ні — «рушій у джерелах не названо».
3. Визнач умови, за яких тенденція посилить мою проблему, і горизонт
   (роки), якщо він є в джерелах.
4. Познач, що EXPLICIT (прямо в джерелі), а що INFERRED (з зіставлення).
Не прогнозуй без джерел. Не узагальнюй «більшість досліджень» без
підрахунку ID.
```

---

> DATE: 2026-12-15
> Auto
> Notebook LLM
> Related: [[old Traceability]], [[old Method Map]]
> [MB]

Стрес-тест 3 пунктів наукової новизни проти корпусу ПЗ4 у [[09_Novelty Stress Test]].

Що взято для ланцюжка:

Підтверджено рівні всіх 3 пунктів новизни з точковими уточненнями для Пунктів 1 і 3; використано у [[old Traceability]] та [[old Method Map]].

Промпт:

```
Використовуй лише джерела цього блокнота.
Мої пункти наукової новизни:
1. [Вперше запропоновано] метод покласово-чутливої (*class-aware*) внутрішньо-JVM ізоляції та адаптивного керування конкурентністю нативних викликів (`JNI`, `Panama FFM`, *upcalls*) для віртуальних потоків (`JDK 21`–`25`), який поєднує подієвий AIMD із конформним запасом безпеки (*conformal prediction*), ранній *backpressure* (*admission control / fail-fast*) і роздільний моніторинг хвостових затримок ($P_{99}$) швидких сокетних I/O-запитів та нативного класу, що запобігає ефекту *composition masking* і захищає пул носіїв без модифікації JVM/ОС та без ручної розмітки точок скасування.
2. [Удосконалено] механізм адаптивного обмеження конкурентності та *lock-free* координації на нативній межі JVM (у вигляді легкої Java-бібліотеки-обгортки), який, на відміну від офлайн-навчених контролерів для класичних платформних пулів і статичних семафорних bulkhead-ів, підтримує мінімальну квоту обслуговування нативного класу (баланс відмов $V_L / V_{zah}$) без незгасаючих осциляцій, деградації швидкого I/O та роздування `Heap`/`Max RSS`/`NMT`.
3. [Набуло подальшого розвитку] методику емпіричної факторної декомпозиції та оцінювання деградації віртуальних потоків JVM (`JDK 21` проти `JDK 25` після `JEP 491`, `G1GC` проти `ZGC`) на апаратно ізольованому bare-metal стенді (`cgroups + CPU pinning`, `JFR`, `NMT`, `eBPF`), що кількісно визначає внесок закріплення потоків-носіїв відносно позапулової контенції та Парето-компроміс *(покласова `P99` швидкого I/O vs покласовий `Goodput` у межах SLO vs `Heap`/`Max RSS`/`NMT`)* порівняно з 4 базовими стратегіями.
Для кожного пункту:
3. знайди 1–3 джерела, які найбільше загрожують новизні; поясни,
   що саме вони вже зробили (з посиланням);
4. оціни, чи відповідає заявлений рівень («вперше запропоновано» /
   «удосконалено» / «набуло подальшого розвитку») знайденому;
5. вкажи, яким результатом мого дослідження пункт можна перевірити;
6. запропонуй точніше формулювання, якщо рівень завищено.
Не стверджуй про роботи поза блокнотом. Якщо загроз не виявлено,
напиши «у корпусі не виявлено» і назви, що ще варто перевірити
поза корпусом.
```

---

> DATE: 2026-12-15
> gemini-4-neon-medium
> Gemini / CLI (Web Search: `semanticscholar.org`, `arxiv.org`)
> Related: [[10_Traceability Auditor]], [[09_Novelty Stress Test]], [[Traceability]], [[Method Map]]
> [ABT]

Зовнішня перевірка поза корпусом (фільтр `2025–2026`) для пункту наукової новизни рівня **«вперше запропоновано»** з [[10_Traceability Auditor]] та [[09_Novelty Stress Test]] (*«метод покласової внутрішньо-JVM ізоляції та адаптивного керування конкурентністю на межі JNI/FFM проти composition masking»*).

Що взято для ланцюжка:

Підтверджено відсутність прямих наукових аналогів поза корпусом за `2025–2026` роки — рівень **«вперше запропоновано»** зберігається для цільового синтезу (покласова внутрішньо-JVM ізоляція й адаптивне керування конкурентністю на межі `JNI`/`Panama FFM` у віртуальних потоках `JDK 21–25` проти *composition masking* без змін JVM/ОС).

| Система / пошуковий запит (`2025–2026`) | Результат | Найближчі знайдені джерела | Чи загрожує пункту «вперше запропоновано» |
| --- | --- | --- | --- |
| `semanticscholar.org` / `arxiv.org`: `"virtual threads" ("JNI" OR "Panama" OR "FFM") ("P99" OR "tail latency" OR "isolation" OR "concurrency control") 2025 2026` | **0** релевантних наукових праць на перетині | Праці 2025–2026 рр. розглядають окремо: еволюцію Virtual Threads (`JEP 491`, JDK 24/25), безпеку/zero-copy у `Panama FFM` та ізоляцію хвостових затримок мікросервісів | **Ні** (прямий перетин у наукових базах порожній) |
| `semanticscholar.org`: `("class-aware" OR "composition masking") ("isolation" OR "concurrency control" OR "backpressure" OR "tail latency") 2025 OR 2026` | **1** точна наукова праця | *Composition Masking and the Limits of Aggregated Tail-Latency Metrics under Heterogeneous Workloads* — Pintye, Kovács, Lovas (*IEEE Access*, Vol. 14, pp. 157677–157700, 2026) — **уже в корпусі як `A82`** | **Ні** (лише формалізація проблеми *composition masking* без реалізації контролера JVM/Virtual Threads; поза корпусом нових реалізацій не виявлено) |
| `semanticscholar.org` + Web: `"virtual threads" Java ("backpressure" OR "adaptive concurrency" OR "pinning" OR "JNI" OR "Foreign Function") 2025 OR 2026` | **0** рецензованих праць із методом; інженерні блоги | Технічні огляди (`InfoQ`, `SapMachine`, інженерні блоги 2025–2026): підтверджують збереження нативного *pinning* у `JNI`/`FFM` після `JEP 491` та радять ручні `Semaphore` або зовнішній *rate limiting* | **Ні** (немає формального методу покласової внутрішньо-JVM ізоляції й адаптивного керування конкурентністю проти *composition masking*) |
| `semanticscholar.org` + Web: `"Java virtual threads" "carrier" pinning native "backpressure" OR "load shedding" OR "isolation" 2025 2026` | **0** рецензованих праць на межі `JNI`/`FFM`; інженерні статті | Практичні публікації описують загальні патерни AIMD / *load shedding* або `Semaphore` для зовнішніх залежностей (БД, зовнішні API) без прив’язки до `JNI`/`FFM` *carrier pinning* | **Ні** (не адресовано нативну межу JVM і покласове *composition masking*) |

Промпт:

```
ЗАДАЧА
Для пункту з рівнем «вперше запропоновано» @[pz5/01_llm/09_Traceability Auditor.md] @[pz5/01_llm/09_Novelty Stress Test.md] виконайте ручну перевірку поза корпусом: Semantic Scholar або Asta Paper Finder за ключовими словами пункту, фільтр 2025–2026. Результат має бути записаний у журнал.

РЕЗУЛЬТАТ
Запиши результат у журнал @[Research Log.md] . Заміни старі данні в ньому.
```

# ПЗ 6

### Початок

> DATE: 2026-12-17
> gemini-4-neon-medium
> Gemini / CLI (Web Search: `semanticscholar.org`, `arxiv.org`)
> Related: [[10_Traceability Auditor]], [[09_Novelty Stress Test]], [[Traceability]], [[Method Map]]
> [ABT]

```
ЗАДАЧА
Відредактуй @[pz6/00_init/Frame Simple.md] із використанням скілу clear-wrting .
Роби акцент для простоту не технічого користувача, це повинно бути короткий текст опис досллдження а не технічна документація.
Додавай деякі технічні деталі лише для уточнення а не для опису всього.
Не змінюй поняття та механізми, проводь загальні аналогії аніж точні пояснення.

РЕЗУЛЬТАТ
Ввідредагований @[pz6/00_init/Frame Simple.md] від інженерної задухи простою мовою.
```

---

> DATE: 2026-12-18
> gemini-4-neon-medium
> Gemini / CLI
> Related: [[Frame Simple]], [[Frame Simple R2]], [[Idea Bank]]
> [ABT]

Методологічне спостереження за переходом від Раунду 1 до Раунду 2 брейнрайтингу 6-3-5 у [[Idea Bank]] (ідеї `ID-01`–`ID-43`): усунення ефекту якоріння (*anchoring bias*) та критика формулювання постановки.

Що взято для ланцюжка:

1. **Критика Раунду 1 (`ID-01`–`ID-18`, [[Frame Simple]]):** блок «Три опорні ідеї» (`AIMD`/світлофор, конформний запас, два лічильники) діяв як підказка рішення — учасники переважно деталізували «світлофор» (`ID-06`, `ID-09`, `ID-12`). Крім того, як прямо підтвердив учасник `Atom`, метафора кав’ярні створювала ілюзію, що ми «бачимо» працівників за стійкою — через це кожен учасник питав *«чому не можна просто подивитися, який носій заблокований?»*, і з’являлися технічно неможливі без патчу `ForkJoinPool` ідеї прямого моніторингу чи маршрутизації на конкретний носій (`ID-15`, `ID-17`).
2. **Корекція постановки для Раунду 2 ([[Frame Simple R2]]):** вилучено блок опорних ідей і список 6 статей, а аналогію кав’ярні замінено на **автоматизований кол-центр із закритою телефонною станцією** + явний список 3 заборон. Обидва учасники (`Iva` та `Atom`) підтвердили, що нова метафора миттєво поставила правильні ментальні межі та зробила 4 умови `RQ2` значно зрозумілішими. Водночас `Atom` зафіксував залишковий недолік для нетехнічних учасників: скупчення JVM-термінів (`JNI`, `Panama FFM`, `upcalls`, `Goodput`, `Max RSS`, `NMT`, `P99`) створює зайве когнітивне навантаження.
3. **Зафіксований ефект у Раунді 2 (`ID-19`–`ID-43`):** дивергенція ідей помітно зросла, і замість переказу «світлофора» сформувалися нові повторювані класи рішень у межах стандартної JVM: дедуплікація активних ідемпотентних викликів `In-Flight Coalescing / Singleflight` (3 незалежні учасники: `ID-23`, `ID-26`, `ID-31`), лінива алокація нативної пам’яті / пул `FFM`-слабів і `malloc_trim(0)` після шторму (`ID-24`, `ID-30`, `ID-36`, `ID-42`), GC-фільтрована пасивна діагностика та детектування «віку активних викликів» (`ID-22`, `ID-27`, `ID-29`, `ID-34`, `ID-39`), безперервний `O(1)`-бюджет часу носіїв і запобіжник «першої хвилі» з кривою «ціни страховки» (`ID-40`, `ID-41` від `Mat`), автокласифікація `CPU-bound` vs `Block-bound` та карантин функцій (`ID-20`, `ID-25`, `ID-33`, `ID-37`, `ID-43`), перевірка залишкового дедлайну проти `P90` та гібридна черга зі «старінням» (`ID-35`, `ID-38`), а також ідеї нетехнічного учасника `Vad` — фіксований резерв `N − 1` (`ID-28`) та `fast-path / event-loop` для коротких запитів (`ID-32`).

Промпт:

```
ЗАДАЧА
Проаналізуй ідеї з Раунду 1 (ID-01–ID-18) та Раунду 2 (ID-19–ID-43) у @[pz6/00_init/Idea Bank.md].
Визнач, на які частини постановки (@[pz6/00_init/Frame Simple.md] vs @[pz6/00_init/Frame Simple R2.md]) спиралися учасники, зафіксуй критику Раунду 1 і вплив переформулювання на дивергенцію ідей у @[Research Log.md].
```

---

ПРомпт:

```
ЗАДАЧА
Виділи всі ідеї та розподіли їх за такими категоріями:
- Ідея (3-5 речення)
- Кластер 
- Примітка

Занеси ідеї в банк. Перекладай їх на укр.

ІДЕЇ:
Cпрости кожну окрему ідею до 3-5, якщо більше, реченнь виділивши саме оснвоне.
Раунд 1, Код людини: , H
"""

"""

РЕЗУЛЬТАТ
Запиши нові ідеї до таблиці в @pz6/00_init/Idea Bank.md
```

---

> DATE: 2026-12-18
> gemini-4-neon-high
> Gemini
> Tags: AI, pz6, ideation
> Related: [[00_Structured Ideation Facilitator]], [[Frame]], [[Idea Bank]], [[01_Divergence Guard]]

### 00. Структурована ідеація (SCAMPER, аналогії, розділення)
- **Що додалося:** згенеровано 15 нових ідей (`ID-44`–`ID-58`: 5 SCAMPER, 5 міждоменних аналогій, 5 принципів розділення) і внесено до [[Idea Bank]].
- **Що змінилося:** банк розширено поза межі брейнрайтингу 6-3-5 — з’явилися механізми дворежимного fast-path (`ID-56`), компактної зони очікування (`ID-50`), ієрархічних квот (`ID-57`) і фазової декомпозиції `upcall`-колбеків (`ID-58`).

Промпт:

```
ROLE
Виступай як фасилітатор сесії ідеації в дослідницькій лабораторії програмної інженерії.

INPUT
HMW:
Як ми могли б у межах одного стандартного процесу JVM (без модифікації рантайму чи ОС) обмежити взаємний вплив блокувальних нативних викликів і швидких I/O-запитів, щоб розробники фреймворків та оператори високонавантажених JVM-сервісів могли під час короткочасних сплесків (bursts) утримувати покласову P99 швидких I/O-запитів у межах SLO й зберігати Goodput без надмірного зростання Max RSS та Heap (спричиненого лавинним накопиченням черги очікуючих віртуальних потоків через нативне блокування пулу носіїв)?

RQ2:
Як спроєктувати й інстанціювати у стандартному процесі JVM (JDK 21–25, без модифікації рантайму чи ОС і без ручної розмітки точок скасування) метод покласової ізоляції та легкий адаптивний регулятор конкурентності з покласовим зворотним зв’язком, щоб обмежувати нативні виклики під сплесками зі стабілізацією ліміту конкурентності (без незгасаючих осциляцій), без деградації штатного Goodput, без надмірного зростання Heap, Max RSS і NMT committed та без повного голодування нативного класу?

Обмеження:
- Час: 6 місяців (~4 год/день); повне оцінювання H1–H3 (15–30 прогонів) зосереджено на основній конфігурації OpenJDK 25 + G1GC, тоді як JDK 21 і ZGC перевіряються через однофакторний аналіз чутливості (OFAT).
- Дані: синтетичний двокласовий потік (швидкі сокетні I/O-запити + реальні C/C++ блокувальні виклики й upcalls через JNI та Panama FFM, 15–30 незалежних прогонів із перезапуском JVM); живого продакшн-трафіку та оркестрації контейнерів немає.
- Обчислення: одна ізольована bare-metal робоча станція — Intel Core i5-10400F (6 фізичних ядер, не-NUMA x86_64, SMT вимкнено, cgroups/taskset 4+2 ядра), 32 GB RAM, Arch Linux (без Docker); відкритий стек (OpenJDK 21/25 LTS, G1GC/ZGC, GCC/Clang, Maven, JMH, HdrHistogram, JFR, NMT, async-profiler, perf/eBPF, Python).
- API-бюджет: лише відкриті інструменти та безкоштовні API (бюджет — 0).
- Учасники: 1 дослідник (індивідуальна магістерська робота); без індустріального партнера, зовнішніх респондентів або команди практиків.
- Архітектурне обмеження: без зміни внутрішньої структури ForkJoinPool та переписування стандартної JVM.

Найближче відоме рішення (A53, Atropos):
У роботі A53 перевантаження вирішують не відкиданням «жертв» на вході, а вибірковим скасуванням задач-винуватців, які монополізують внутрішні ресурси застосунку. Розробник вручну інтегрує в код легкі виклики трасування (getResource, freeResource, slowByResource) для синхронізації, черг і пам’яті та реєструє вбудовану функцію скасування самого застосунку (setCancelInitiator, наприклад sql_kill у MySQL). Під час виконання оцінювач аналізує ці траси й обчислює дві метрики — рівень конкуренції (contention level) та потенційний виграш від звільнення ресурсу (resource gain), на основі яких рушій політик обирає й примусово скасовує саме задачу-винуватця. Це дозволяє утримувати 96% пропускної здатності та P99 у межах 1,16× при частці відмов < 0,01%, але критично залежить від ручної розмітки коду (22–74 SLOC) та наявності безпечного вбудованого механізму скасування всередині самого сервісу.

Мої ідеї (НЕ повторювати і не перефразовувати):
- ID-15 (Відкритий API для нативних задач із неблокувальним регулятором маршрутизації): створити явний відкритий API для позначення нативних задач і побудувати неблокувальний регулятор, який на основі цієї інформації перерозподіляє виконання задач на незаблоковані потоки-носії.
- ID-16 (Плавне нарощування потоків-носіїв із резервуванням 1 вільного носія для I/O): плавно збільшувати кількість потоків-носіїв під навантаженням, але завжди залишати щонайменше один носій вільним від нативних задач, щоб гарантувати комфортний пріоритет для швидких мережевих I/O-запитів.
- ID-17 (Спільна атомарна комірка стану носіїв для адаптивної маршрутизації): створити спільну атомарну (безблокувальну) комірку пам’яті для всіх потоків-носіїв, у яку записуються спостереження й метрики стану кожного з них. На основі цих даних регулятор адаптивно маршрутизує нові задачі.
- ID-18 (Компенсаційний розподіл задач за формулою теорії масового обслуговування (СМО)): замість спроб повністю унеможливити блокування потоків-носіїв мінімізувати кількість заблокованих носіїв без обмеження неблокувальних робіт; простій компенсується за рахунок іншого ресурсу (крім пропускної здатності) на основі формули СМО для оптимального розподілу задач.
- ID-19 (Типізована задача-обгортка зі спільною пам’яттю для спостережуваності та СМО): розробити власний тип задачі-обгортки, який через спільну пам’ять відстежує, що, як і куди виконується, підвищуючи спостережуваність і надаючи вхідні параметри для керування за моделями СМО.
- ID-20 (Попереднє маркування задач за ризиком блокування потоку-носія): маркувати задачі наперед, щоб виокремлювати виклики, які саме зараз можуть заблокувати потік-носій, від неблокувальних I/O-операцій, підсилюючи покласову спостережуваність і роздільний допуск.
- ID-21 (Аналітичне виявлення аномалій за показниками JVM для зниження тиску на пул): аналітично знаходити аномальні показники в потоках на основі метрик JVM і за цими сигналами проактивно зменшувати тиск на пул потоків-носіїв.

TASK
Запропонуй 15 нових концепцій:
- 5 — за SCAMPER до найближчого рішення (по одній на літери S, C, A, E, R; вкажи літеру);
- 5 — аналогії механізмів з трьох суміжних/зовнішніх галузей: (1) управління повітряним рухом (слотування смуг і зони очікування), (2) медичне сортування у відділеннях невідкладної допомоги (тріаж і розподіл критичних ресурсів), (3) балансування навантаження в електромережах (автоматичне частотне розвантаження й буферні накопичувачі); назви механізм-джерело;
- 5 — розв'язання суперечності «покласова хвостова затримка P99 швидких I/O-запитів під сплесками нативних викликів (та утримання Heap/Max RSS/NMT у межах) має покращитися, але тоді погіршується штатний Goodput та доступність нативного класу (ризик голодування)» прийомами розділення (у часі, у просторі, за умовою, система / частини).

Для кожної концепції вкажи: назва; суть (2 речення); механізм; чим відрізняється від моїх ідей.

RULES
Не оцінюй концепції. Не посилайся на статті. Не повторюй мої ідеї навіть іншими словами. Якщо концепція вимагає ресурсів поза обмеженнями, все одно запиши її, але познач «поза обмеженнями».

OUTPUT
Таблиця «# | Метод | Назва | Суть | Механізм | Відмінність».
```

---

> DATE: 2026-12-19
> gemini-4-neon-medium
> Gemini
> Additional: mb
> Tags: AI, pz6, ideation
> Related: [[01_Divergence Guard]], [[Frame]], [[Idea Bank]], [[00_Structured Ideation Facilitator]], [[02_Clusters]], [[02_Morphological Matrix]]

### 01. Перевірка дивергенції (`Divergence Guard`)
- **Що додалося:** виокремлено 4 типові напрями банку (`T1`–`T4`) і 9 спільних неявних припущень (`П1`–`П9`); згенеровано 10 дивергентних концепцій поза типовими напрямами (`К-01`–`К-10`, зокрема статичний лінтер `.so`, `eventfd`-завершення, «мілкий стек» очікувача, офлайн-симуляція політик).
- **Що змінилося:** зафіксовано сліпі зони банку (прив’язка до рантайм-шлюзу і центрального лімітера) та розширено простір пошуку для морфологічної матриці.

Промпт:

```
Ось рамка задачі:
HMW:
Як ми могли б у межах одного стандартного процесу JVM (без модифікації рантайму чи ОС) обмежити взаємний вплив блокувальних нативних викликів і швидких I/O-запитів, щоб розробники фреймворків та оператори високонавантажених JVM-сервісів могли під час короткочасних сплесків (bursts) утримувати покласову P99 швидких I/O-запитів у межах SLO й зберігати Goodput без надмірного зростання Max RSS та Heap (спричиненого лавинним накопиченням черги очікуючих віртуальних потоків через нативне блокування пулу носіїв)?

RQ2:
Як спроєктувати й інстанціювати у стандартному процесі JVM (JDK 21–25, без модифікації рантайму чи ОС і без ручної розмітки точок скасування) метод покласової ізоляції та легкий адаптивний регулятор конкурентності з покласовим зворотним зв’язком, щоб обмежувати нативні виклики під сплесками зі стабілізацією ліміту конкурентності (без незгасаючих осциляцій), без деградації штатного Goodput, без надмірного зростання Heap, Max RSS і NMT committed та без повного голодування нативного класу?

Обмеження:
- Час: 6 місяців (~4 год/день); повне оцінювання H1–H3 (15–30 прогонів) зосереджено на основній конфігурації OpenJDK 25 + G1GC, тоді як JDK 21 і ZGC перевіряються через однофакторний аналіз чутливості (OFAT).
- Дані: синтетичний двокласовий потік (швидкі сокетні I/O-запити + реальні C/C++ блокувальні виклики й upcalls через JNI та Panama FFM, 15–30 незалежних прогонів із перезапуском JVM); живого продакшн-трафіку та оркестрації контейнерів немає.
- Обчислення: одна ізольована bare-metal робоча станція — Intel Core i5-10400F (6 фізичних ядер, не-NUMA x86_64, SMT вимкнено, cgroups/taskset 4+2 ядра), 32 GB RAM, Arch Linux (без Docker); відкритий стек (OpenJDK 21/25 LTS, G1GC/ZGC, GCC/Clang, Maven, JMH, HdrHistogram, JFR, NMT, async-profiler, perf/eBPF, Python).
- API-бюджет: лише відкриті інструменти та безкоштовні API (бюджет — 0).
- Учасники: 1 дослідник (індивідуальна магістерська робота); без індустріального партнера, зовнішніх респондентів або команди практиків.
- Архітектурне обмеження: без зміни внутрішньої структури ForkJoinPool та переписування стандартної JVM.

Ось банк ідей, що вже є: .
1. Опиши 3–4 «типові» напрями, до яких тяжіє банк.
2. Запропонуй 8–10 концепцій, які свідомо НЕ належать до жодного
   з цих напрямів (інший механізм, інший момент втручання, інший
   користувач, інше джерело даних).
3. Для кожної вкажи, яке припущення типових напрямів вона порушує.
Не оцінюй ідеї. Не посилайся на статті.

```

---

> DATE: 2026-12-19
> Tags: pz6, clustering
> Related: [[02_Clusters]], [[Frame]], [[Idea Bank]], [[01_Divergence Guard]], [[02_Morphological Matrix]], [[03_Concept Novelty & Grounding]], [[Apparatus]]

### 02a. Кластеризація та фільтрація банку ідей (`ID-01`–`ID-68`)
- **Що змінилося:** вилучено 5 ідей критичної червоної зони, що суперечать обмеженням [[Apparatus]] (`ID-15`, `ID-17`, `ID-55`, `ID-59`, `ID-62`); злито 12 груп дублікатів (`63 → 42` унікальні концепції).
- **Що додалося:** 7 кластерів із покриттям чистими людськими ідеями `H` у кожному (`0` із 7 кластерів лише із ШІ). Підрахунок для журналу: всього активних `63` (`42` унікальні); `H = 15` (`23,8%` сирих / `31,0%` унікальних — зафіксовано наближення до порога `33,3%`), `AI-A = 40`, `AI-B (Mat) = 8`, усього `H+AI = 48`.

---

> DATE: 2026-12-19
> gemini-4-neon-high
> Gemini
> Additional: abt
> Tags: AI, pz6, architecture
> Related: [[02_Morphological Matrix]], [[Frame]], [[Idea Bank]], [[01_Divergence Guard]], [[02_Clusters]], [[Cross-Runtime Isolation Patterns]], [[03_Concept Novelty & Grounding]], [[Decision]]

### 02b. Морфологічна матриця та 5 концепцій-шляхів (`M1`–`M5`)
- **Що додалося:** матриця `3 виміри × 4 значення` (64 комбінації: `D1` розміщення/втручання, `D2` мат. апарат, `D3` управління пам’яттю), проєкція 6 найближчих робіт ПЗ4 (`A80`, `A53`, `A35`, `A82`, `A26`, `D03`) та 5 концепцій-шляхів **M1–M5**.
- **Що змінилося:** від окремих ідей банку здійснено перехід до цілісних архітектурних кандидатів; 4 концепції (`M1`, `M2`, `M4`, `M5`) поєднують значення вимірів, яких немає разом у найближчих роботах ПЗ4.

Промпт:

```
ЗАДАЧА

Виміри 
- (момент втручання) механізм розміщення де знаходиться робота віразу в пул або через додаткову чергу
- на якому мат. апараті базується статистичному, МСО, точна функція розподілу, тощо
- як само управляємо пам'яюттю
  
  
  
(наприклад: джерело знань; подання знань; момент застосування; хто ухвалює рішення; спосіб оновлення), 2–4 значення на вимір. Позначте 4–6 концепцій як шляхи через матрицю. Принаймні одна концепція має поєднувати значення, яких немає разом у найближчих роботах ПЗ4.
```

---

> DATE: 2026-12-19
> Auto
> Notebook LLM
> Additional: mb+, cross-memory: off
> Tags: AI, pz6, evaluation
> Related: [[03_Concept Novelty & Grounding]], [[Frame]], [[Idea Bank]], [[02_Clusters]], [[02_Morphological Matrix]], [[09_Final PZ4 Synthesis]], [[04_Scoring Bias Check]], [[Decision]]

### 03. Стрес-тест новизни та опори на корпус ПЗ4 (`M1`–`M5`)
- **Що додалося:** перевірка всіх 5 концепцій виключно на корпусі ПЗ4 — зафіксовано близькі механізми, `kernel theories` і антипатерни (`A35`, `A52`, `A66`, `A82`, `A108`, `A14`, `A17`, `A26`, `A27`, `D02`, `D03`).
- **Що змінилося:** підтверджено **високу** новизну для `M1`, `M2`, `M4`, `M5` (`D1.3`, `D1.4`, `D3.2`, `D3.3` та активна `D2.4` у корпусі відсутні) і **середню** для `M3`; результати використано для оцінювання критерію `К1` у [[Decision]].

Промпт:

```
Використовуй лише джерела цього блокнота.
Концепції M1–M5 описано в «00_Morphological Matrix & Idea Bank».

Для кожної концепції:
1. знайди джерела, де запропоновано такий самий або дуже близький
   механізм (ID, що саме збігається);
2. знайди kernel theories або перевірені проєктні знання, які
   пояснюють, чому механізм може працювати (ID, умови);
3. знайди антипатерни: де подібне не спрацювало і чому (ID);
4. оціни новизну відносно корпусу: висока / середня / низька
   з поясненням.

Якщо в корпусі нічого не знайдено, напиши «у корпусі не виявлено».
Не узагальнюй без ID. Таблиця з номерами посилань.
```

---

> DATE: 2026-12-19
> gemini-4-neon-high
> Gemini
> Tags: AI, pz6, evaluation
> Related: [[04_Scoring Bias Check]], [[02_Morphological Matrix]], [[03_Concept Novelty & Grounding]], [[05_ Skeptical Proposal Reviewer]], [[Decision]]

### 04. Матриця рішень, чутливість та аудит упередженості оцінок
- **Що додалося:** у [[Decision]] обраховано зважені бали (`M1 = 4.55`, `M3 = 4.20`, `M4 = 3.80`, `M5 = 3.40`, `M2 = 3.15`) та 12 сценаріїв чутливості ±10 в. п. (лідер **M1** і порядок `M1 > M3 > M4` незмінні в усіх 12 сценаріях).
- **Що змінилося:** аудит [[04_Scoring Bias Check]] підтвердив точність арифметики, але виявив 8 невідповідностей шкалі та ознаки упередження на користь `M1` (недооцінка складності 3 модулів у `К3`, вимога калібрування у `К4`, ризики «осиротілих» `FFM`-слабів і `exchangeability` у `К5`, вузький відрив `0.35` від `M3`).

Промпт:

```
Ось критерії з вагами, мої оцінки концепцій і обґрунтування:

## 1. Шкала оцінювання (1–5)

| Критерій                         | 5                                                                | 4                                                                      | 3                                                                             | 2                                                                      | 1                                    |
| -------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ---------------------------------------------------------------------- | ------------------------------------ |
| **К1. Новизна (ПЗ4)**            | Висока за стрес-тестом; ≥2 виміри/механізми відсутні в корпусі   | Висока за синтезом; 1 ключовий вимір відсутній, інші мають аналоги     | Середня; компоненти покриті в корпусі, нова інтеграція/контекст               | Низька; близький аналог уже існує в корпусі                            | Фактичний дублікат                   |
| **К2. Релевантність (RQ)**       | Закриває всі вимоги `RQ2` і `H1`–`H3` у межах стандартної JVM    | Закриває більшість вимог, але має частковий компроміс по `H2` або `H3` | Закриває частину причин, але конфліктує з обмеженням `Frame`/`RQ2`            | Слабкий або непрямий вплив на ключові причини                          | Не відповідає `RQ2`                  |
| **К3. Здійсненність (6–9 міс.)** | Проста реалізація на стандартному стеку з великим запасом часу   | Реалістично за 6 міс. для 1 дослідника, помірна складність інтеграції  | Висока інженерна складність (3+ нестандартні модулі або C/C++), ризик строків | Гранично ризиковано для 1 дослідника за 6 міс.                         | Нереалістично в межах бюджету/часу   |
| **К4. Оцінюваність на даних**    | Прямо перевіряє `H1`–`H3` проти 4 бейзлайнів на наявному стенді  | Перевіряється, але потребує додаткових умов/розбиття сценаріїв         | Ускладнене чесне порівняння з 4 JVM-бейзлайнами або часткова видимість метрик | Слабка порівнянність на синтетичному стенді                            | Неможливо оцінити на доступних даних |
| **К5. Ризики (5 = низькі)**      | Мінімальні технічні й методологічні ризики                       | Низькі технічні ризики; помірні методологічні компроміси               | Помірні технічні ризики (калібрування, кеш-контенція, життєвий цикл ресурсів) | Високі технічні/рамкові ризики (C/C++ пам’ять, вихід за межі обгортки) | Критичні ризики провалу              |
| **К6. Компетентності автора**    | Повністю у базовому стеку Java/JVM проєкту (`Frame`/`Apparatus`) | Переважно базовий стек + помірне освоєння нових методів                | Потребує поглибленої спеціалізації поза базовим JVM-стеком                    | Суттєвий розрив у навичках                                             | Поза компетентностями                |

## 2. Зведена таблиця оцінок і зважених балів (`M1`–`M5`)

Формула: $S = \sum_{i=1}^{6} w_i \cdot r_i$. У клітинках показано `оцінка (зважений внесок)`.

| Критерій                                     | Вага ($w_i$) | **M1** (`D1.3→D2.3→D3.2`) | **M2** (`D1.2→D2.2→D3.3`) | **M3** (`D1.1→D2.1→D3.1`) | **M4** (`D1.2→D2.4→D3.2`) | **M5** (`D1.4→D2.1→D3.2`) |
| -------------------------------------------- | :----------: | :-----------------------: | :-----------------------: | :-----------------------: | :-----------------------: | :-----------------------: |
| **К1. Новизна відносно корпусу ПЗ4**         |     25%      |         5 (1.25)          |         3 (0.75)          |         3 (0.75)          |         5 (1.25)          |         5 (1.25)          |
| **К2. Релевантність проблемі і RQ**          |     20%      |         5 (1.00)          |         4 (0.80)          |         4 (0.80)          |         4 (0.80)          |         3 (0.60)          |
| **К3. Здійсненність за 6–9 місяців**         |     20%      |         4 (0.80)          |         2 (0.40)          |         5 (1.00)          |         3 (0.60)          |         3 (0.60)          |
| **К4. Оцінюваність на доступних даних**      |     20%      |         5 (1.00)          |         4 (0.80)          |         5 (1.00)          |         4 (0.80)          |         3 (0.60)          |
| **К5. Ризики (5 — низькі)**                  |     10%      |         3 (0.30)          |         3 (0.30)          |         4 (0.40)          |         2 (0.20)          |         2 (0.20)          |
| **К6. Відповідність компетентностям автора** |      5%      |         4 (0.20)          |         2 (0.10)          |         5 (0.25)          |         3 (0.15)          |         3 (0.15)          |
| **Зважений бал ($S$)**                       |   **100%**   |         **4.55**          |         **3.15**          |         **4.20**          |         **3.80**          |         **3.40**          |
| **Місце**                                    |      —       |           **1**           |           **5**           |           **2**           |           **3**           |           **4**           |

---

## 3. Короткі обґрунтування оцінок із посиланнями на джерела

### M1. Адаптивний конформний fast-path із лінивими аренами (`D1.3 → D2.3 → D3.2`) — **4.55 (1-ше місце)**

| Критерій               |  Бал  | Обґрунтування та джерела                                                                                                                                                                                                                                                                                                                                             |
| ---------------------- | :---: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **К1. Новизна**        | **5** | Оцінка стрес-тесту — **Висока** ([[03_Concept Novelty & Grounding]]): адаптивне перемикання `inline ↔ offload` для Virtual Threads (`D1.3`) і пул `FFM`-арен із байтовим бюджетом (`D3.2`) у корпусі не виявлено; конформні межі є в `A35`, але з важким Sparse GP і глобальним `P99` (без покласових `HdrHistogram`/`EWMA` і `A82`).                                |
| **К2. Релевантність**  | **5** | Напряму закриває всі 4 вимоги `RQ2` і `H1`–`H3` ([[Apparatus]], [[03_Root Cause Challenger]]): `D1.3` розв’язує конфлікт `P99` під сплеском vs штатний `Goodput` (`H1`+`H2`), покласова конформна межа (`A35`, `A82`) стабілізує ліміт проти осциляцій, а `D3.2` прямо обмежує `Heap`, `Max RSS` і `NMT` (`H3`, `A52`, `A66`) без змін JVM/ОС чи нативних бібліотек. |
| **К3. Здійсненність**  | **4** | Укладається в 6 місяців одного дослідника на стандартному стеку (`OpenJDK 21/25`, `Panama FFM`, `HdrHistogram`, `JMH`, [[Frame]]), але складніша за `M3` через узгодження 3 модулів (`inline ↔ offload`, калібрування конформного запасу, пул слабів для «осиротілих» викликів).                                                                                     |
| **К4. Оцінюваність**   | **5** | Повністю перевіряється за `H1`–`H3` проти всіх 4 бейзлайнів на ізольованому *bare-metal* стенді (`OpenJDK 25 + G1GC`, OFAT для `JDK 21`/`ZGC`, `HdrHistogram`, `JFR`, `NMT`, `eBPF`, [[Apparatus]]).                                                                                                                                                                 |
| **К5. Ризики**         | **3** | Помірні технічні ризики: можливе «тремтіння» перемикання `inline ↔ offload`, чутливість калібрування $\alpha$ під різними профілями спайків (`A35`), а також помилки життєвого циклу `FFM`-арен (антипатерн `Arena.ofConfined` в `A52`).                                                                                                                             |
| **К6. Компетентності** | **4** | Базується на основному JVM-стеку дослідження (`JDK 21–25`, `FFM`, `HdrHistogram`, [[Frame]]), потребує лише акуратного налаштування непараметричного конформного вікна й off-heap пулу.                                                                                                                                                                              |

### M2. СМО-прогнозний дескрипторний буфер (`D1.2 → D2.2 → D3.3`) — **3.15 (5-те місце)**

| Критерій               |  Бал  | Обґрунтування та джерела                                                                                                                                                                                                                                                                      |
| ---------------------- | :---: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **К1. Новизна**        | **3** | Оцінка стрес-тесту — **Середня** ([[03_Concept Novelty & Grounding]]), проте 2 з 3 складових мають близькі аналоги в корпусі (*lock-free* черга `D03`, СМО `A27`/`D02`), і ключова новизна зосереджена в 1 вимірі (`D3.3` — дескриптори без стеків віртуальних потоків) та їхньому синтезі.   |
| **К2. Релевантність**  | **4** | Сильно б’є по накопиченню `Heap` (Гіпотеза 1 в [[03_Root Cause Challenger]], `A66`) та ізоляції (`H1`), але постійна проміжна черга й пул (`D1.2`) додають накладні витрати на штатний `Goodput`/`P50` (`H2`), СМО вимагає стаціонарності (`D02`), а `NMT`/off-heap не контролюється напряму. |
| **К3. Здійсненність**  | **2** | Високий обсяг складної низькорівневої розробки для 1 дослідника за 6 міс. ([[Frame]]): оптимізована *lock-free* черга без *false sharing* (`D03`), дематеріалізація стеків віртуальних потоків (`D3.3`) та онлайн-оцінка параметрів СМО `M/M/c/K`.                                            |
| **К4. Оцінюваність**   | **4** | Вимірюється на *bare-metal* стенді (`H1`–`H3`), але демонстрація виграшу `D3.3` вимагає моделювання глибоких стеків фреймворку, а перевірка СМО — додаткового контролю законів розподілу потоку (`D02`).                                                                                      |
| **К5. Ризики**         | **3** | Технічні ризики: деградація *lock-free* черги через трафік когерентності кешу під високою конкуренцією (антипатерн `D03`), порушення передумов стаціонарності СМО під сплесками (`D02`), ризик втрати контексту при дескрипторному очікуванні.                                                |
| **К6. Компетентності** | **2** | Потребує спеціалізованого досвіду в *lock-free* структурах (`VarHandle`/padding, `D03`) і прикладному налаштуванні моделей СМО поза базовим Java-інструментарієм.                                                                                                                             |

### M3. Подієвий `AIMD`-світлофор із резервом носіїв та `Fail-Fast` (`D1.1 → D2.1 → D3.1`) — **4.20 (2-ге місце)**

| Критерій               |  Бал  | Обґрунтування та джерела                                                                                                                                                                                                                                                                                                    |
| ---------------------- | :---: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **К1. Новизна**        | **3** | Оцінка стрес-тесту — **Середня** ([[03_Concept Novelty & Grounding]]): базові патерни добре покриті в корпусі (`A26` — AIMD, `A14` — резерв ядер, `A17` — Fail-Fast, `A82` — покласовий `P99`); новизна полягає переважно в адаптації прямого шлюзу `D1.1` для Virtual Threads із триколірним гістерезисом.                 |
| **К2. Релевантність**  | **4** | Повністю вписується в обмеження `RQ2` і закриває `H1` (резерв `N − 1`, покласова `P99`), стабілізацію (`AIMD`, `A26`) і `Heap` (`Fail-Fast`, `A17`). Водночас резерв `N − 1` на 4 виділених ядрах ([[Frame]]) може урізати штатний нативний `Goodput` (`H2`), а `D3.1` контролює off-heap/`NMT` (`H3`) лише опосередковано. |
| **К3. Здійсненність**  | **5** | Найпростіша й найнадійніша реалізація у стандартній JVM (`java.util.concurrent`, `HdrHistogram`, триколірний `AIMD`): мінімум коду й найбільший запас часу на 15–30 прогонів та OFAT ([[Frame]]).                                                                                                                           |
| **К4. Оцінюваність**   | **5** | Ідеально й напряму порівнюється з 4 бейзлайнами (`RQ3`, [[Apparatus]]) без додаткових припущень щодо навантаження; однаково працює для `JNI`, `FFM` та *upcalls*.                                                                                                                                                           |
| **К5. Ризики**         | **4** | Найнижчі технічні ризики серед усіх концепцій (чиста Java без off-heap пулінгу й C-коду); основні ризики методологічні — підбір таймаутів (антипатерн статичних таймаутів `A17`) та поріг `H2` через резерв `N − 1`.                                                                                                        |
| **К6. Компетентності** | **5** | Максимальна відповідність стандартному JVM-стеку та теорії-ядру `A26`, уже опрацьованій у [[Frame]] та [[Apparatus]].                                                                                                                                                                                                       |

### M4. Аналітична суміш розподілів + `LIFO+CoDel` із пулом арен (`D1.2 → D2.4 → D3.2`) — **3.80 (3-тє місце)**

| Критерій               |  Бал  | Обґрунтування та джерела                                                                                                                                                                                                                                                                              |
| ---------------------- | :---: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **К1. Новизна**        | **5** | Оцінка стрес-тесту — **Висока** ([[03_Concept Novelty & Grounding]]): переведення діагностичної суміші `A82` в активну таблицю політик (`D2.4`), черга `LIFO+CoDel` зі «старінням» (`D1.2`) та `malloc_trim(0)` (`D3.2`) у корпусі відсутні.                                                          |
| **К2. Релевантність**  | **4** | Прямо усуває *composition masking* (`A82`), гасить осциляції через таблицю політик і контролює off-heap/`NMT` (`D3.2`, `H3`), але офлайн-політики слабше реагують на несподівані зміни профілю сплеску (антипатерн `SORA`/`W4` в `A35`), а обов’язкова черга додає overhead у штатному режимі (`H2`). |
| **К3. Здійсненність**  | **3** | Вимагає побудови окремого офлайн-симулятора / розв’язувача суміші розподілів ([[02_Morphological Matrix]]), кастомної черги `LIFO+CoDel` зі «старінням» і `FFM`-інтеграції `malloc_trim(0)` — значний обсяг робіт для 6 міс.                                                                          |
| **К4. Оцінюваність**   | **4** | Метрики `H1`–`H3` вимірюються на стенді, але оцінювання таблиці політик вимагає суворого розділення трейсів калібрування і тестування (*out-of-distribution* сплески типу `W4` у `A35`), щоб уникнути перенавчання.                                                                                   |
| **К5. Ризики**         | **2** | Ризик деградації при зміні розподілу тривалостей нативного коду (`A35`), ризик перевищення квоти відмов $V_L / V_{zah} > 0.85$ (`Apparatus`) або голодування у `LIFO`, а також прив’язка `malloc_trim(0)` до `glibc`/Linux.                                                                           |
| **К6. Компетентності** | **3** | Потребує додаткової експертизи в аналітичній декомпозиції сумішей розподілів, дискретно-подієвому моделюванні та поведінці нативного алокатора `glibc`.                                                                                                                                               |

### M5. Нативне асинхронне завершення (`eventfd`) + `PI`-обмежувач + ліниві арени (`D1.4 → D2.1 → D3.2`) — **3.40 (4-те місце)**

| Критерій               |  Бал  | Обґрунтування та джерела                                                                                                                                                                                                                                                                                             |
| ---------------------- | :---: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **К1. Новизна**        | **5** | Оцінка стрес-тесту — **Висока** ([[03_Concept Novelty & Grounding]]): асинхронне нативне завершення через `pthread` + `eventfd`/`pipe` для відмонтування Virtual Threads (`D1.4`) і чорноскриньковий `PI`-регулятор (`D2.1`) у корпусі не виявлено.                                                                  |
| **К2. Релевантність**  | **3** | Радикально знімає *pinning* носіїв (`A66`), але **частково суперечить рамці `RQ2` і [[Frame]]**: вимагає власного C/C++ адаптера з пулом `pthread`, тобто не працює прозоро над довільною сторонньою нативною бібліотекою; крім того, пул `pthread` переносить накладні витрати `Max RSS` на нативну сторону (`H3`). |
| **К3. Здійсненність**  | **3** | Подвійна інженерна складність: C/C++ пул `pthread` + `eventfd`/`pipe` + обробка *upcalls* + Java неблокувальний канал + `PI`-контролер + пул `FFM`-слабів у межах 6 місяців одного дослідника ([[Frame]]).                                                                                                           |
| **К4. Оцінюваність**   | **3** | Ускладнює коректне порівняння «яблука до яблук» із 4 JVM-бейзлайнами (`RQ3`, [[Apparatus]]), оскільки змінює сам спосіб виклику C/C++ функції та ускладнює підтримку *upcalls*; частина нативної пам’яті `pthread` невидима для `NMT` (фіксується лише в `Max RSS`).                                                 |
| **К5. Ризики**         | **2** | Найвищі ризики: помилки керування пам’яттю і синхронізацією в C/C++ (*use-after-free*, *deadlock*, витоки `Max RSS`), складність `AttachCurrentThread` для *upcalls* і ризик методологічної критики за вихід за межі «чистої Java-обгортки» ([[Frame]]).                                                             |
| **К6. Компетентності** | **3** | Вимагає високого рівня системного програмування на C/C++ (`pthreads`, `eventfd`, низькорівневий JNI lifecycle) поза основним фокусом JVM-дослідження.                                                                                                                                                                |

---


1. Знайди оцінки, обґрунтування яких не відповідає шкалі
   або суперечить обґрунтуванням інших концепцій.
2. Вкажи ознаки упередження на користь однієї концепції
   (завищені оцінки за суб'єктивними критеріями, ігнорування ризиків).
3. Перерахуй зважені бали і перевір мої обчислення.
Не змінюй ваги і не обирай концепцію за мене.

```

---

> DATE: 2026-12-19
> gemini-4-neon-high
> Gemini
> Additional: mb, cross-memory: off
> Tags: AI, pz6, evaluation
> Related: [[05_ Skeptical Proposal Reviewer]], [[Frame]], [[Apparatus]], [[Decision]], [[02_Morphological Matrix]], [[Концептуальна модель артефакту]]

### 05. Скептичне рецензування пропозиції M1 (рівень ICSE/FSE)
- **Що додалося:** 6 найсильніших заперечень проти **M1** (порушення `exchangeability` конформного запасу під спайками, інкрементальність композиції на `JNI`/`FFM`, небезпека «осиротілих» `FFM`-слабів і TLS-афінності без скасування, конфаундинг `RQ1`/відсутність абляції/`OFAT`, «сліпота зворотного зв’язку» в `OPEN`, загроза *Routine Design* за Gregor і Hevner).
- **Що змінилося:** межі артефакту (зокрема відсутність гарантій TLS у `offload` та відмова від скасування C/C++) зафіксовано в `Паспорті артефакту` ([[Концептуальна модель артефакту]]), а заперечення №1 і №5 стали основою тесту ключового припущення.

Промпт:

```
ROLE
Виступай як скептичний рецензент дослідницької пропозиції
на конференцію рівня ICSE / FSE.
INPUT
Проблема і RQ:


Невідомо, як і за яких умов у стандартному процесі JVM (`JDK 21–25`) одночасно утримувати покласову `P99` швидких I/O-запитів у межах SLO, зберігати штатний `Goodput` й обмежувати `Heap`, `Max RSS` та `NMT` без осциляцій і голодування нативного класу за наявності блокувальних нативних викликів під сплесками.

1. **RQ1 (описово-порівняльне / причинно-наслідкове):** Як змінюються покласові хвостові затримки ($P_{95}$, $P_{99}$) швидких сокетних I/O-запитів, корисна пропускна здатність (`Goodput`) та споживання пам’яті (`Heap`, `Max RSS`, `NMT committed`) у віртуальних потоках JVM під сплесками навантаження на нативній межі `JNI`/`Panama FFM` (*upcalls*), і який відносний внесок (домінантний чинник) має закріплення потоку-носія порівняно з контенцією поза пулом потоків-носіїв (насичення CPU, паузи GC/safepoints, системні блокування ОС) та затримкою детекції сплеску?
2. **RQ2 (конструктивне):** Як спроєктувати й інстанціювати у стандартному процесі JVM (`JDK 21–25`, без модифікації рантайму чи ОС і без ручної розмітки точок скасування) метод покласової ізоляції та легкий адаптивний регулятор конкурентності з покласовим зворотним зв’язком, щоб обмежувати нативні виклики під сплесками навантаження зі стабілізацією ліміту конкурентності (без незгасаючих осциляцій), без деградації штатного `Goodput`, без надмірного зростання `Heap`, `Max RSS` і `NMT committed` та без повного голодування нативного класу?
3. **RQ3 (оцінно-порівняльне):** Як розроблений метод і легка Java-бібліотека-обгортка співвідносяться з 4 каліброваними базовими стратегіями (`default ForkJoinPool`, статичний семафорний Bulkhead, виділений `FixedThreadPool`, мінімально розширений пул потоків-носіїв) за Парето-фронтом *(покласова `P99` швидких I/O-запитів vs `Goodput` vs `Heap`/`Max RSS`/`NMT committed`)* на основній конфігурації `OpenJDK 25 + G1GC`, і за яких меж параметрів навантаження (тривалість нативного блокування, частка нативних запитів, тип сплеску; однофакторний аналіз чутливості `OFAT` для `JDK 21` і `ZGC`) спостерігається виграш або деградація?

Обрана концепція:

**М1. Адаптивний конформний fast-path із лінивими аренами**
У тиші короткі нативні виклики йдуть напряму у віртуальному потоці (без втрати Goodput). Щойно покласова `P99` швидких I/O-запитів із легким ковзним конформним запасом (на `HdrHistogram`/`EWMA`, без GP) наближається до SLO, потік перемикається на обмежену чергу та пул-ізолятор. Нативні буфери виділяються лише після допуску з пулу багаторазових `FFM`-арен із байтовим бюджетом і відкладеним поверненням «осиротілих» слабів. Новизна грунтується на основі поєднання легких покласових конформних меж з адаптивним `inline ↔ offload` та off-heap бюджетом `FFM`-арен, чого немає в важливих роботах.                       

Найближчі роботи (короткий опис з ПЗ4):
- A80: *pBox* — внутрішньопроцесні домени ізоляції продуктивності із затримкою «шумних» задач (знижує інтерференцію в 15 із 16 кейсів на 86,3% у середньому), але вимагає модифікації ядра Linux 5.4, ручної розмітки API, утримує лише 53,9% пропускної здатності та не охоплює стандартну JVM і Virtual Threads.
- A53: *Atropos* — внутрішньопроцесний фреймворк (зокрема для Java) таргетованого скасування задач-винуватців (утримує 96% пропускної здатності та `P99` у межах 1,16×), але потребує ручної інтеграції API та вбудованих точок скасування в коді, що часто неможливо для сторонніх нативних бібліотек на межі `JNI`/`Panama FFM`.
- A35: *CloudSafe-TP* — локальний адаптивний контролер пулу потоків JVM із конформним калібруванням верхньої межі `P99` та штрафом за зміну розміру пулу проти осциляцій (знижує порушення `P99` SLO до 2,48% проти 23,76% у ANN), але спирається на важкий офлайн-навчений розріджений GP, працює з `ThreadPoolExecutor` на `OpenJDK 17` і використовує лише глобальний `P99` без покласового розділення.
- A82: *Composition Masking* — формалізація ефекту маскування складом і математичне доведення непридатності глобального `P95` для змішаних класів із обґрунтуванням покласового контролю (*class-sensitive QoS*), але позиціюється виключно як діагностичний аналіз без контролера чи бібліотеки для JVM.
- A26: *AIMD-Inspired Switching Control* — подієва схема `AIMD` із проміжним буфером допуску та доведенням збіжності й обмеженості черг за змінного навантаження, але це математично-симуляційна модель для розподілених вузлів, а не легка Java-обгортка для Virtual Threads.
- D03: *Optimizing Lock-Free Containers* — оптимізовані за локальністю пам’яті *lock-free* черги (вирівнювання, *padding*, `volatile`) для подолання *backpressure* під високою конкуренцією, але без інтеграції з адаптивним регулятором конкурентності та конформним запасом.

TASK
Назви 6 найсильніших заперечень: новизна (2), здійсненність (1),
оцінюваність (1), ризики (1), загроза рутинного дизайну за Gregor
і Hevner (1). Для кожного — запитання, на яке автор має відповісти.
RULES
Не пропонуй іншої теми. Не вигадуй робіт.
OUTPUT
Таблиця «# | Заперечення | Тип | Запитання».
```

---

> DATE: 2026-12-19
> Gemini / CLI
> Related: [[06_Design Principle Formalizer]], [[06a_Design Principle Formalizer]], [[02_Morphological Matrix]], [[Концептуальна модель артефакту]]
> [ABT]

### Аудит і ревізія принципів проєктування M1 (`06` → `06a`): усунення дрейфу до `AIMD` та *lock-free* черги

**Причина ревізії:** під час аналізу результату першої ітерації [[06_Design Principle Formalizer]] виявлено ефект якоріння моделі на елементах інших концепцій морфологічної матриці ([[02_Morphological Matrix]]). Через те, що у вхідній таблиці Kernel Theories промпту v1 залишилися `A26` (подієвий `AIMD`) і `D03` (кастомна *lock-free* черга з *padding*), а в описі концепції M1 було згадано *«обмежену lock-free чергу»*, модель вбудувала в принципи проєктування M1 два чужорідні механізми:
- **подієвий `AIMD`-контролер (`A26`)** у `DP3` — хоча за матрицею це вимір `D2.1` (концепція **M3**), тоді як **M1** базується на непараметричних конформних межах (`D2.3`);
- **кастомну *lock-free* чергу з вирівнюванням/padding (`D03`)** у `DP4` — хоча це елемент **M2**, який підвищує інженерну складність і технічний ризик (кеш-контенція), не будучи частиною **M1**.

**Прийняте рішення:**
1. Зберегти [[06_Design Principle Formalizer]] як первинний слід v1 (для прозорості журналу та фіксації ефекту якоріння).
2. Створити очищену версію промпту [[06a_Design Principle Formalizer]]: вилучити `A26` (`AIMD`) і `D03` (*lock-free* черга) зі списку теорій та опису M1, замінити чергу на стандартну обмежену чергу JDK і додати явну заборону на підмішування елементів M2/M3 у блок `RULES`.
3. Синхронно очистити [[Концептуальна модель артефакту]] (`Паспорт артефакту`, `C4 Level 2` і таблицю відповідності контейнерів) від `AIMD` і *lock-free* черги.

**Таблиця відповідності результату v1 ([[06_Design Principle Formalizer]]) із концепцією M1 (`D1.3 → D2.3 → D3.2`):**

| Принцип (v1) | Вимір / компонент M1 | Статус відповідності M1 | Зайве / запозичене з іншої концепції | Дія у версії `06a` |
| --- | --- | --- | --- | --- |
| **DP1.** Покласовий конформний моніторинг хвоста + індикатор тиску на носії | `D2.3` (`HdrHistogram`/`EWMA`, ковзна конформна межа $\overline{L}_{99}$) | **Відповідає M1** (`A82`, `A35`; прогалини зафіксовано) | Немає | Зберегти |
| **DP2.** Двостанний шлюз `OPEN ↔ GUARDED` (`inline ↔ offload`) із гістерезисом | `D1.3` (*fast-path* `VarHandle` у тиші ↔ ізоляція під сплеском) | **Переважно відповідає M1** | Часткова опора на `A26` (перемикальний AIMD — M3) | Залишити демпфування за `A35`, прибрати `A26` |
| **DP3.** Під’ядерний `Bulkhead` ($C < C_{\text{avail}}$) + подієвий `AIMD`-регулятор | `D1.3` (компактний пул) + `D2.3` (конформний регулятор) | **Дрейф (якоріння на M3)** | **Подієвий `AIMD` (`A26`)** — вимір `D2.1` (M3) | Видалити `A26`/`AIMD`; залишити $C < C_{\text{avail}}$ (`A14`, `A27`) + конформний регулятор (`A35`) |
| **DP4.** Ранній *backpressure*, квота $V_L / V_{zah} \le 0{,}85$ + вирівняна *lock-free* черга | `D1.3`/`D3.2` (обмежена черга, раннє відсікання, квота) | **Дрейф (якоріння на M2)** | **Кастомна *lock-free* черга з *padding* (`D03`)** + `A26` (M2/M3) | Видалити `D03` і `A26`; замінити на стандартну обмежену чергу JDK (`A17`, `D02`) |
| **DP5.** Лінива off-heap алокація, байтовий бюджет, пул `FFM`-арен без `ThreadLocal`, відкладене повернення слабів | `D3.2` (ліниві `FFM`-арени + байтовий бюджет) | **Повністю відповідає M1** (`A66`, `A52`, `A17`; прогалини зафіксовано) | Немає | Зберегти |

Промпт v1 ([[06_Design Principle Formalizer]]):

```
ROLE
Виступай як методолог Design Science Research (DSR), який формалізує узагальнені принципи проєктування за схемою Gregor, Kruse & Seidel (2020), щоб вивести артефакт за межі рутинного дизайну.

INPUT

### 1. Контекст, користувачі, цілі та межі (з паспорта артефакту)
- **Користувачі:** розробники серверних JVM-фреймворків (`JDK 21–25`) та архітектори / оператори (SRE/DevOps) високонавантажених JVM-сервісів.
- **Контекст:** один стандартний процес JVM (`OpenJDK 21–25`, `G1GC`/`ZGC`), двокласове навантаження у віртуальних потоках — швидкі неблокувальні сокетні I/O-запити + блокувальні C/C++ нативні виклики й *upcalls* через `JNI` та `Panama FFM` у штатному режимі та під короткочасними сплесками (*bursts*).
- **Цілі (H1–H3):**
  - утримувати покласову `P99` швидких I/O-запитів у межах SLO під сплесками (без повного голодування нативного класу: $V_L / V_{zah} \le 0{,}85$);
  - зберігати штатний `Goodput` (≥ 90% від `ForkJoinPool`, `P50` ≤ +5%);
  - стримувати пікові `Heap`, `Max RSS` і `NMT committed` без незгасаючих осциляцій ліміту конкурентності.
- **Межі (що свідомо НЕ робимо):** без модифікації JVM, `ForkJoinPool` чи ядра ОС; без примусового скасування чи ручної розмітки точок скасування в C/C++ коді; без важкого офлайн-ML (Sparse GP / ANN); без гарантій потокової афінності (TLS) нативних бібліотек у режимі `offload`.

### 2. Обрана концепція (M1: Адаптивний конформний fast-path із лінивими аренами, `D1.3 → D2.3 → D3.2`)
У штатному режимі (стан `OPEN`) короткі нативні виклики йдуть напряму у віртуальному потоці через мінімальну перевірку стану (без втрати штатного `Goodput` і без перемикань контексту). Щойно покласова `P99` швидких I/O-запитів із легким ковзним конформним запасом безпеки (на `HdrHistogram`/`EWMA`, без важкого GP) та/або індикатор тиску на носії наближаються до порога SLO, шлюз переходить у захищений режим (`GUARDED`): нативні виклики перенаправляються в обмежену *lock-free* чергу та компактний ізольований пул (*Bulkhead*) із адаптивним лімітом допуску, демпфуванням осциляцій (гістерезис/вікно охолодження) і квотою проти голодування нативного класу ($V_L / V_{zah} \le 0{,}85$). Нативні буфери не виділяються до проходження шлюзу: в черзі діє байтовий бюджет, а після допуску off-heap сегменти орендуються з пулу багаторазових `FFM`-арен (слабів) із відкладеним поверненням для «осиротілих» викликів (без `ThreadLocal`-буферів у віртуальних потоках).

### 3. Kernel Theories та перевірені проєктні знання з мого огляду ПЗ4

| ID | Елемент | Тип | Суть і умови | Доказ |
| --- | --- | --- | --- | --- |
| **A82** | Модель змішаного розподілу затримок і ефект *Composition Masking* | Kernel Theory | За неоднорідних класів (легкі $L$, важкі $H$, частка $r$) глобальні `P95`/`P99` маскують деградацію окремого класу; необхідний роздільний (*per-class*) моніторинг. | HIGH (аналітичний вивід + хмарний експеримент) |
| **A35** | Конформне калібрування верхньої межі `P99` + штраф за осциляції | Kernel Theory | Верхня безпечна межа $\overline{L}_{99} = \mu_{99} + Q_{1-\alpha}\sigma_{99}$ захищає від недооцінки хвоста під сплесками (на відміну від точкових ML/ANN), а штраф $w_\Delta$ гасить осциляції пулу. | HIGH (5 прогонів OCI: −77,1…89,6% порушень SLO) |
| **A26** | Перемикальна модель дискретних подій із подієвим `AIMD`-керуванням | Kernel Theory | За невідомого піково-обмеженого навантаження $\lambda(t)$ і буфера допуску подієве `AIMD` гарантує збіжність (Joint Spectral Radius) і обмеженість черги без складного ML. | HIGH (формальне доведення + Kubernetes) |
| **A27** | Замкнена модель СМО (`M/M/1` + CTMC) для насичення планувальника | Kernel Theory | Спільний планувальник ($\mu_b$) насичується при $k\mu_e > \mu_b$; обґрунтовує верхню межу активної конкурентності важких задач. | HIGH (CTMC-вивід + Intel/AMD) |
| **D02** | Багатоканальна СМО (`M/M/n/m`) із покласовим розділенням і балансом відмов | Kernel Theory | Розділення черг за класами складності та контроль пропорції відмов $V_L / V_{zah}$ обмежують перевантаження без повного голодування важкого класу. | MEDIUM (аналітична модель СМО) |
| **A14** | Обмеження активної конкурентності нижче числа фізичних ядер | Проєктне знання | Утримання активної конкурентності $C < C_{\text{avail}}$ залишає запас ядер для ОС та чутливих до затримок I/O-задач. | HIGH (MongoDB/MySQL: $P_{99}$/Вт до 2,18×) |
| **A17** | Ранній серверний *load shedding* / *backpressure* при перевантаженні | Проєктне знання | Коли черга загрожує SLO, зсув контролю на вхід і раннє відхилення знижують `P99` та зберігають `Goodput` краще за накопичення черги. | HIGH (Online Boutique: −81…92% `P99`) |
| **A52** | *Zero-copy* `MemorySegment` і перевикористання `FFM Arena` | Проєктне знання | Перевикористання арен усуває копіювання $O(n)$ і накладні витрати алокації; створення `Arena.ofConfined` у циклах AOT дає сповільнення 9,1–85,0×. | HIGH (JMH + GraalVM Native Image) |
| **A66** | Відмова від важких `ThreadLocal`-буферів у Virtual Threads | Проєктне знання / антипатерн | Тисячі віртуальних потоків із `ThreadLocal`-буферами провокують GC-колапс (паузи до 520 мс); потрібен обмежений спільний пул буферів. | HIGH (Quarkus + JFR + heap dump, 4× прискорення) |
| **D03** | *Lock-free* черги з вирівнюванням і локальністю пам’яті | Проєктне знання | *Padding* і локальність пам’яті в *lock-free* чергах усувають *false sharing* під високою конкуренцією. | HIGH (емпіричне дослідження черг) |

TASK
Сформулюй **4–5 принципів проєктування** (DP1–DP5) для концепції M1 суворо у формі Gregor et al.:
«Щоб досягти [мета] для [користувач] у [контекст], застосуйте [механізм], тому що [обґрунтування]».

Для кожного принципу додатково вкажи:
1. **Теоретична опора:** конкретний ID (`A82`, `A35`, `A26`, `A27`, `D02`, `A14`, `A17`, `A52`, `A66`, `D03`) із наданого списку.
2. **Граничні умови (коли принцип НЕ працює):** за яких умов навантаження, бібліотек або рантайму принцип втрачає силу.
3. **Відповідність компоненту M1:** який елемент артефакту реалізує цей принцип.

RULES
- Якщо певний механізм M1 (наприклад, перемикання `inline ↔ offload`, відкладене повернення «осиротілих» слабів або детекція миттєвого сплеску до блокування всіх носіїв) не підтримується жодною з наданих теорій чи проєктних знань, **явно познач «обґрунтування бракує»** і поясни, чого саме бракує.
- Не додавай жодних теорій, статей чи ID поза наданим списком.
- Формулюй принципи як переносні проєктні знання (рівень *Improvement / Exaptation*), а не як інструкцію до одного класу Java.

OUTPUT
Нумерований список DP1–DP5 у заданій формі + зведена таблиця «DP | Механізм | Теоретична опора (ID або "обґрунтування бракує") | Гранична умова».
```

---

> DATE: 2026-12-19
> gemini-4-neon-high
> Gemini
> Additional: mb+
> Tags: AI, pz6, architecture
> Related: [[06a_Design Principle Formalizer]], [[06_Design Principle Formalizer]], [[02_Morphological Matrix]], [[Концептуальна модель артефакту]], [[04_Solution Core]], [[03_Concept Novelty & Grounding]]

### 06a. Формалізація очищених принципів проєктування M1 (Gregor et al., v2)
- **Що змінилося:** повторний прогін без `A26`/`AIMD` і `D03`/*lock-free* черги дав чистий набір `DP1`–`DP5`, повністю узгоджений із шляхом M1 (`D1.3 → D2.3 → D3.2`) та C4-діаграмами контексту й контейнерів у [[Концептуальна модель артефакту]].
- **Що додалося:** явно зафіксовано 3 зони «обґрунтування бракує», які формують предмет емпіричної перевірки та виводять роботу за межі *Routine Design*: (1) перемикання `inline ↔ offload` і детекція миттєвого тиску на носії (`DP1`), (2) непараметрична ковзна конформна межа на `HdrHistogram`/`EWMA` і дискретний гістерезис (`DP2`), (3) байтовий бюджет черги й відкладене повернення «осиротілих» `FFM`-слабів (`DP5`).

Промпт:

```
ROLE
Виступай як методолог Design Science Research (DSR), який формалізує узагальнені принципи проєктування за схемою Gregor, Kruse & Seidel (2020), щоб вивести артефакт за межі рутинного дизайну.

INPUT

### 1. Контекст, користувачі, цілі та межі (з паспорта артефакту)
- **Користувачі:** розробники серверних JVM-фреймворків (`JDK 21–25`) та архітектори / оператори (SRE/DevOps) високонавантажених JVM-сервісів.
- **Контекст:** один стандартний процес JVM (`OpenJDK 21–25`, `G1GC`/`ZGC`), двокласове навантаження у віртуальних потоках — швидкі неблокувальні сокетні I/O-запити + блокувальні C/C++ нативні виклики й *upcalls* через `JNI` та `Panama FFM` у штатному режимі та під короткочасними сплесками (*bursts*).
- **Цілі (H1–H3):**
  - утримувати покласову `P99` швидких I/O-запитів у межах SLO під сплесками (без повного голодування нативного класу: $V_L / V_{zah} \le 0{,}85$);
  - зберігати штатний `Goodput` (≥ 90% від `ForkJoinPool`, `P50` ≤ +5%);
  - стримувати пікові `Heap`, `Max RSS` і `NMT committed` без незгасаючих осциляцій ліміту конкурентності.
- **Межі (що свідомо НЕ робимо):** без модифікації JVM, `ForkJoinPool` чи ядра ОС; без примусового скасування чи ручної розмітки точок скасування в C/C++ коді; без важкого офлайн-ML (Sparse GP / ANN); без гарантій потокової афінності (TLS) нативних бібліотек у режимі `offload`; без `AIMD`-контролера (віднесено до концепції M3) і без кастомної *lock-free* черги з *padding* (віднесено до концепції M2).

### 2. Обрана концепція (M1: Адаптивний конформний fast-path із лінивими аренами, `D1.3 → D2.3 → D3.2`)
У штатному режимі (стан `OPEN`) короткі нативні виклики йдуть напряму у віртуальному потоці через мінімальну перевірку стану (`VarHandle`, без черги та без втрати штатного `Goodput`). Щойно покласова `P99` швидких I/O-запитів із легким ковзним конформним запасом безпеки (непараметрична оцінка на `HdrHistogram`/`EWMA`, без GP і без `AIMD`) та/або індикатор тиску на носії наближаються до порога SLO, шлюз переходить у захищений режим (`GUARDED`): нативні виклики перенаправляються у стандартну обмежену чергу JDK та компактний ізольований пул (*Bulkhead*, активна конкурентність $C < C_{\text{avail}}$) із конформним регулюванням ліміту допуску, демпфуванням осциляцій (гістерезис/вікно охолодження) і квотою проти голодування нативного класу ($V_L / V_{zah} \le 0{,}85$). Нативні буфери не виділяються до проходження шлюзу: в черзі діє байтовий бюджет, а після допуску off-heap сегменти орендуються з пулу багаторазових `FFM`-арен (слабів) із відкладеним поверненням для «осиротілих» викликів (без `ThreadLocal`-буферів у віртуальних потоках).

### 3. Kernel Theories та перевірені проєктні знання з мого огляду ПЗ4 (відфільтровано під M1)

| ID | Елемент | Тип | Суть і умови | Доказ |
| --- | --- | --- | --- | --- |
| **A82** | Модель змішаного розподілу затримок і ефект *Composition Masking* | Kernel Theory | За неоднорідних класів (легкі $L$, важкі $H$, частка $r$) глобальні `P95`/`P99` маскують деградацію окремого класу; необхідний роздільний (*per-class*) моніторинг. | HIGH (аналітичний вивід + хмарний експеримент) |
| **A35** | Конформне калібрування верхньої межі `P99` + штраф за осциляції | Kernel Theory | Верхня безпечна межа $\overline{L}_{99} = \mu_{99} + Q_{1-\alpha}\sigma_{99}$ захищає від недооцінки хвоста під сплесками (на відміну від точкових ML/ANN), а штраф $w_\Delta$ гасить осциляції ліміту пулу. | HIGH (5 прогонів OCI: −77,1…89,6% порушень SLO) |
| **A27** | Замкнена модель СМО (`M/M/1` + CTMC) для насичення планувальника | Kernel Theory | Спільний планувальник ($\mu_b$) насичується при $k\mu_e > \mu_b$; обґрунтовує верхню межу активної конкурентності важких задач. | HIGH (CTMC-вивід + Intel/AMD) |
| **D02** | Багатоканальна СМО (`M/M/n/m`) із покласовим розділенням і балансом відмов | Kernel Theory | Розділення черг за класами складності та контроль пропорції відмов $V_L / V_{zah}$ обмежують перевантаження без повного голодування важкого класу. | MEDIUM (аналітична модель СМО) |
| **A14** | Обмеження активної конкурентності нижче числа фізичних ядер | Проєктне знання | Утримання активної конкурентності $C < C_{\text{avail}}$ залишає запас ядер для ОС та чутливих до затримок I/O-задач. | HIGH (MongoDB/MySQL: $P_{99}$/Вт до 2,18×) |
| **A17** | Ранній серверний *load shedding* / *backpressure* при перевантаженні | Проєктне знання | Коли черга загрожує SLO, зсув контролю на вхід і раннє відхилення знижують `P99` та зберігають `Goodput` краще за накопичення черги. | HIGH (Online Boutique: −81…92% `P99`) |
| **A52** | *Zero-copy* `MemorySegment` і перевикористання `FFM Arena` | Проєктне знання | Перевикористання арен усуває копіювання $O(n)$ і накладні витрати алокації; створення `Arena.ofConfined` у циклах AOT дає сповільнення 9,1–85,0×. | HIGH (JMH + GraalVM Native Image) |
| **A66** | Відмова від важких `ThreadLocal`-буферів у Virtual Threads | Проєктне знання / антипатерн | Тисячі віртуальних потоків із `ThreadLocal`-буферами провокують GC-колапс (паузи до 520 мс); потрібен обмежений спільний пул буферів. | HIGH (Quarkus + JFR + heap dump, 4× прискорення) |

TASK
Сформулюй **4–5 принципів проєктування** (DP1–DP5) для концепції M1 суворо у формі Gregor et al.:
«Щоб досягти [мета] для [користувач] у [контекст], застосуйте [механізм], тому що [обґрунтування]».

Для кожного принципу додатково вкажи:
1. **Теоретична опора:** конкретний ID (`A82`, `A35`, `A27`, `D02`, `A14`, `A17`, `A52`, `A66`) із наданого списку.
2. **Граничні умови (коли принцип НЕ працює):** за яких умов навантаження, бібліотек або рантайму принцип втрачає силу.
3. **Відповідність компоненту M1:** який елемент артефакту реалізує цей принцип.

RULES
- **Сувора межа M1 (`D1.3 → D2.3 → D3.2`):** НЕ включай у принципи `AIMD`-контролер (`A26`, належить концепції M3) та кастомну *lock-free* чергу з *padding* (`D03`, належить концепції M2) — черга в M1 є стандартною обмеженою чергою JDK, а регулятор базується на непараметричних конформних межах (`D2.3`).
- Якщо певний механізм M1 (наприклад, перемикання `inline ↔ offload`, ковзний конформний запас на `HdrHistogram`/`EWMA`, відкладене повернення «осиротілих» слабів або детекція миттєвого сплеску до блокування всіх носіїв) не підтримується жодною з наданих теорій чи проєктних знань, **явно познач «обґрунтування бракує»** і поясни, чого саме бракує.
- Не додавай жодних теорій, статей чи ID поза наданим списком.
- Формулюй принципи як переносні проєктні знання (рівень *Improvement / Exaptation*), а не як інструкцію до одного класу Java.

OUTPUT
Нумерований список DP1–DP5 у заданій формі + зведена таблиця «DP | Механізм | Теоретична опора (ID або "обґрунтування бракує") | Гранична умова».
```

---

> DATE: 2026-12-19
> gemini-4-neon-high
> Gemini
> Tags: AI, pz6, evaluation
> Related: [[07_Spike Planner]], [[Assumption Test]], [[06a_Design Principle Formalizer]], [[Концептуальна модель артефакту]], [[Frame]], [[Apparatus]]

### 07. Планування мінімального прототипу (Спайк №1) та аудит [[Assumption Test]]
- **Що додалося:** спроєктовано 5-компонентний план спайку на 3–6 год (`libblocker.so` blocking + CPU-bound, *open-loop* генератор + SUT через `taskset` 4+2, `M1Gate`, 3 калібровані бейзлайни, Python-оцінювач), зафіксовано 5 scope cuts (без `DP5`/`JNI`/*upcalls*/15–30 прогонів) і 3 джерела хибно позитивного результату (*Coordinated Omission*, підгонка порогів/слабкі бейзлайни, *dead-code elimination*/порядок JIT).
- **Що змінилося:** у [[Assumption Test]] проведено аудит і внесено 8 точкових виправлень: замінено віртуальний зонд `parkNanos` (що замерзає разом із носіями) на незалежний `inFlight` + платформний монітор, винесено *microbursts* у діагностику меж `DP1`, виправлено математичну пастку антиголодування ($V_L / V_{zah} \to V_L / N_{\text{native}} \le 0{,}85$), додано калібрування `H1`/`H2`, формулу конформної межі, JIT-прогрів (`A43`) і схему CSV без наперед вписаних числових значень.

Промпт:

```
Мені потрібно за 3–6 годин перевірити припущення:  **«Ми віримо, що** в межах одного стандартного процесу JVM (`OpenJDK 25 + G1GC`) із фіксованим пулом із $N$ потоків-носіїв (без модифікації `ForkJoinPool` чи ОС) дворежимний шлюз M1 (`OPEN ↔ GUARDED`), керований покласовою оцінкою `P99` швидких I/O-запитів із непараметричною ковзною конформною межею (`HdrHistogram`/`EWMA` + квантиль невідповідності $Q_{1-\alpha}$) та незалежним індикатором тиску на носії, здатний виявити раптовий короткочасний сплеск блокувальних нативних викликів (`Panama FFM`) у межах робочої області `DP1` і перемкнути нативний потік у захищений режим (`GUARDED`, $C < N$) **до критичного зриву покласової `P99` швидких I/O**, одночасно перевершуючи консервативний статичний Bulkhead за штатним `Goodput` у режимі `OPEN` без незгасаючих осциляцій між режимами.»
*(Обсяг тесту №1: ядро `DP1`–`DP3` на `Panama FFM`; перевірка `DP5` — пул `FFM`-слабів, байтовий бюджет і відкладене повернення `H3` — та розширення на `JNI` й upcalls виносяться в окремий спайк №2 / повну інстанціацію).*
Дані: **30–40 синтетичних сценаріїв навантаження у локальному CSV-файлі**, який **формує виключно дослідник до запуску прототипу (ШІ-модель не отримує конкретних числових значень до прогону)**. Задається лише схема файлу (`scenario_id, mode, burst_shape, native_kind, duration_ms, native_share, target_slo_ms`):
• **Основна вибірка (25–30 сценаріїв у межах `DP1`):** штатні відрізки (5 шт.) + ступінчасті (*step-burst*) та наростаючі (*ramp-burst*) сплески для обох типів C-роботи (blocking і CPU-bound) із різними тривалостями й частками нативного класу (конкретні числа підбирає людина);
• **Діагностична підмножина меж `DP1` (5–10 сценаріїв):** надкороткі *microbursts* для фіксації нижньої межі тривалості сплеску, де `DP1` втрачає ефективність (не входять в обов’язковий поріг проходження).
На кожному сценарії після JIT-прогріву фіксується ≥ 10 000 швидких I/O-запитів для коректної оцінки `P99`.
Критерій: Припущення вважається **ПРОЙДЕНИМ**, якщо на основній вибірці (поза діагностичною підмножиною *microbursts*) **одночасно** виконано всі 4 умови:
1. **Відсутність «сліпоти» детекції:** перехід `OPEN → GUARDED` спрацьовує за **≤ 50 мс** від початку сплеску у **≥ 90%** спайкових сценаріїв основної вибірки (у т.ч. ступінчастих).
2. **Захист покласової `P99` (`H1`):** `P99` швидких I/O під сплеском знижується на **≥ 15%**, а частка порушень `P99` SLO — на **≥ 50%** проти *штатного каліброваного статичного Bulkhead* за утримання **частки відмов нативного класу серед вхідних нативних запитів $V_L / N_{\text{native}} \le 0{,}85$** (тобто ≥ 15% нативних запитів обслуговується, без повного голодування; *уточнення знаменника щодо `Apparatus`/`D02`, де $V_{zah}$ як сума відмов усіх класів при $V_{\text{IO}} = 0$ давала б $V_L / V_{zah} = 1{,}0$*).
3. **Збереження штатного режиму (`H2`):** на штатних відрізках `Goodput` вищий на **≥ +15%** проти *консервативного статичного Bulkhead* ТА становить **≥ 90%** від стандартного `ForkJoinPool` при прирості `P50` **≤ +5%**.
4. **Стабільність режимів:** не більше **≤ 2 перемикань** `OPEN ↔ GUARDED` на один ізольований сплеск (відсутність незгасаючих осциляцій при поверненні в `OPEN`).
5. Запропонуй найпростішу конструкцію прототипу (кроки, бібліотеки).
6. Вкажи, що свідомо НЕ треба робити в прототипі.
7. Назви 3 способи, як прототип може дати хибно позитивний
   результат, і як їх уникнути.
Не пиши код, поки я не підтверджу план.

```

---

> DATE: 2026-12-19
> OpenJDK 25.0.5 LTS (G1GC) / GCC / HdrHistogram 2.2.2 / Gemini (`gemini-4-neon-high`)
> Bare-metal Arch Linux (`Intel Core i5-10400F`, `taskset` 4+2, `seed=20261219`)
> Related: [[08_Прототип]], [[07_Spike Planner]], [[Assumption Test]], [[Концептуальна модель артефакту]], [[Apparatus]]

### 08. Реалізація й контрольний прогін Спайку №1 (`M1Gate` на `Panama FFM`)
- **Що додалося:** реалізовано й протестовано прототип (`cpool/`: `libblocker.so`, двопроцесний *open-loop* стенд, `M1Gate`, `NoOpGate`, автокалібровані `StaticBulkhead-H1=4` та `H2=3`, JUnit-тести, `evaluate.py`, 3 графіки SVG/PNG); виконано контрольний прогін на 38 сценаріях (`≥ 19 710` швидких I/O на сценарій, `12 с` JIT-прогрів).
- **Що змінилося:** ключове припущення `DP1`–`DP3` **підтверджено (`PASSED`, 4/4)** і зафіксовано у [[Assumption Test]] із рішенням **залишити M1** та перейти до Спайку №2 (`DP5`/`H3` + `JNI`/*upcalls*):
  - детекція ≤ 50 мс: `23/25 (92.0%)`, медіана `22.56 мс`, макс. `46.58 мс`;
  - `burst P99`: `3 485.70 → 1.55 мс` (`−99.96%`), порушення SLO: `−96.2%`, $V_L / N_{\text{native}} = 0.097 \le 0.85$;
  - штатний `Goodput`: `+15.1%` проти `StaticBulkhead-H2` (малий запас `+0.1%` над порогом — зафіксовано як зону уваги для `RQ3`), `97.5%` від `NoOp`, `P50 = 0.109 мс`;
  - переходи `OPEN ↔ GUARDED`: рівно `2` на всіх `25/25` сплесках; зафіксовано нижню межу `DP1` на *microbursts* (`≥ 150–200 мс` для порушень SLO `< 50%`).
  - *Застереження для чистоти експерименту:* повторити прогін на CSV, сформованому вручну дослідником (без `generate_scenarios.py`).

---

> DATE: 2026-12-20
> OpenJDK 25.0.5 LTS (G1GC) / GCC / HdrHistogram 2.2.2 / Gemini (`gemini-4-neon-high`)
> Bare-metal Arch Linux (`Intel Core i5-10400F`, `taskset` 4+2, `seed=20261219`, `10 с` JIT-прогрів)
> Related: [[08_Прототип]], [[Assumption Test]], [[Концептуальна модель артефакту]], [[06a_Design Principle Formalizer]], [[Apparatus]]

### 08a. Фінальний прогін на ручному наборі (61 сценарій), пилкоподібні тести та межа масштабування M1

- **Що додалося:** власний розширений набір сценаріїв (`my_scenarios.csv`, виправлений автором вручну: 5 штатних, 45 основних сплесків включно з `5–10 с` і `ramp`, 8 *microbursts*, 3 пилкоподібні серії `SAW-*`), 20 оновлених графіків у `pz6/images/` (синхронізовано з `cpool/results/final/charts/`) та оновлені результати й висновки у [[Assumption Test]].
- **Результати (`results/final`, `29 хв 26 с`):** **`3/4 PASS`**, формальний **`FAIL` за критерієм 4 через 1 виняток із 45** (`STEP-S-CPU-04`, `0.4 с` → `4` переходи; решта `44/45 = 97.8%` мають рівно `2` переходи). Детекція ≤ 50 мс: `43/45 (95.6%)` (медіана `22.30 мс`); `burst P99`: `3 309.57 → 2.10 мс` (`−99.9%`, на `5–10 с` сплесках `0.03–0.10 мс`); порушення вікон SLO: `−92.0%`; $V_L / N_{\text{native}} = 0.084$; штатний `Goodput`: `+15.1%` проти `StaticBulkhead-H2` і `97.5%` від `NoOp` (`P50 = 0.126 мс`).
- **Виявлені конструктивні та архітектурні межі M1:**
  1. **Коротка пам’ять фіксованого гістерезису на рідкій пилці:** при паузі між зубцями меншій за `cooldownMs` (`450 мс`) шлюз зшиває серію у `2` переходи (`SAW-DENSE-BLK`: `P99 = 1.34 мс`; `SAW-MED-CPU`: `7.89 мс`). При паузі `800 мс > cooldownMs` (`SAW-SPARSE-BLK`) шлюз повертається в `OPEN` і очищує конформний буфер (`300 мс`), тому кожен зубець пробиває SLO заново (`P99 = 16.31 мс`, `8` переходів). **Рішення:** замінити фіксований `cooldownMs` на адаптивний (експоненційний) перед `RQ3`.
  2. **Межа масштабування за кількістю носіїв ($N$) проти `StaticBulkhead(N − 1)`:** ціна постійного резерву 1 носія дорівнює $1/N$ нативної ємності.
     - У ресурсно-обмежених JVM-контейнерах (`2–8` ядер / vCPU, як на стенді $N = 4$) резерв `N − 1` з’їдає `12–50%` нативної ємності (`−15.1%` штатного `Goodput` і втричі вищі нативні відмови), тому адаптивний `OPEN ↔ GUARDED` у **M1** виправданий.
     - На багатоядерних серверах (`N ≥ 16–32` ядер) зі стабільним I/O-блокуванням резерв 1–2 носіїв коштує лише `1.5–6%` — у цьому режимі дворежимний M1 архітектурно надмірний, а статичний `Bulkhead(N − k)` є простішим і не має затримки детекції ~20 мс.
     - При великому $N$ адаптивний M1 лишається доцільним лише за нестаціонарних CPU-важких сплесків (коли `N − 1` недостатньо і ліміт треба динамічно знижувати сильніше) або коли вузьким місцем стає off-heap пам’ять (`DP5` / `H3`: `Max RSS`, `NMT`, `FFM`-арени).

---

> DATE: 2026-12-20
> Gemini / CLI
> Related: [[Method Map]], [[Assumption Test]], [[08_Прототип]], [[06a_Design Principle Formalizer]], [[Decision]]

### 09. Синхронізація методологічної карти ПЗ5 ([[Method Map]]) за підсумками ПЗ6 та Спайку №1
- **Що змінилося в рядках `RQ2 (метод)`, `RQ2 (інстанціація)` та `RQ3`:**
  1. Вилучено `AIMD` (`A26`) і кастомні *lock-free* черги (`D03`) з методу, очікуваного результату й Пункту 2 новизни; зафіксовано архітектуру **M1 (`D1.3 → D2.3 → D3.2`)** (`VarHandle` fast-path `OPEN ↔ GUARDED`, непараметрична ковзна конформна межа $\overline{L}_{99}$, стандартна `ArrayBlockingQueue`, компактний `Bulkhead` $C < C_{\text{avail}}$, лінивий пул `FFM`-слабів із відкладеним поверненням).
  2. Зафіксовано модифікацію концепції M1 за підсумками часткового спростування критерію 4 у Спайку №1 (`STEP-S-CPU-04` = `4` переходи, рідка пилка `SAW-SPARSE-BLK` = `8` переходів): додано **адаптивний (експоненційний) `cooldown`** замість фіксованого `450 мс`.
  3. Уточнено формулу обмеження в `H1` із $V_L / V_{zah} \le 0{,}85$ на **$V_L / N_{\text{native}} \le 0{,}85$** (усунення математичної пастки при $V_{\text{IO}} = 0$).
  4. Додано в `RQ3` перевірку межі доцільності M1 проти `StaticBulkhead(N − k)` за кількістю ядер $N$ і пилкоподібними профілями.

# ПЗ 7

### Початок

> DATE: 2026-12-20
> gemini-4-neon-medium
> Gemini / CLI (Web Search: `semanticscholar.org`, `arxiv.org`)
> Related: [[10_Traceability Auditor]], [[09_Novelty Stress Test]], [[Traceability]], [[Method Map]]
> [ABT]

```
ЗАДАЧА
Відредактуй @[pz6/00_init/Frame Simple.md] із використанням скілу clear-wrting .
Роби акцент для простоту не технічого користувача, це повинно бути короткий текст опис досллдження а не технічна документація.
Додавай деякі технічні деталі лише для уточнення а не для опису всього.
Не змінюй поняття та механізми, проводь загальні аналогії аніж точні пояснення.

РЕЗУЛЬТАТ
Ввідредагований @[pz6/00_init/Frame Simple.md] від інженерної задухи простою мовою.
```

---

> DATE: 2026-12-20
> Auto
> Notebook LLM
> Tags: AI, pz7, evaluation
> Related: [[01_Evaluation Exemplars]], [[mkm/pz7/00_init/Top Relevant Sources|Top Relevant Sources]], [[00_Дизайн дослідження ПЗ5 і концепція ПЗ6]], [[00_Чернетка GQM і плану]]

### 01. Відбір зразків оцінювання (`Evaluation Exemplars`) та чернетка GQM-плану
- **Що додалося:** на основі корпусу ПЗ4 виділено 5 найближчих досліджень-орієнтирів (`A35`, `A31`, `A43`, `A66`, `A53`) із переліком їхніх стратегій, бейзлайнів, метрик, повторів, статистичних тестів, відкритості коду та ліцензій (`CC BY 4.0`, `ACM Artifacts Available`).
- **Що змінилося:** очищено [[00_Дизайн дослідження ПЗ5 і концепція ПЗ6]], актуалізовано [[mkm/pz7/00_init/Top Relevant Sources|Top Relevant Sources]] до **15 джерел** у межах `M1` (виключено `A24`, `A26`, `A93`, `D03`) та створено [[00_Чернетка GQM і плану]] з 12 незалежними змінними (`IV1`–`IV12`, зокрема сіткою мікстур `fast I/O : native` `20/80 → 80/20`) й оціночною функцією якості $J(s)$ (верифіковано на Спайку №1: `M1 = 0.956` проти `StaticBulkhead-H2 = 0.882`).

---

> DATE: 2026-12-20
> Tags: pz7, gqm, evaluation
> Related: [[02a_GQM 1]], [[00_Чернетка GQM і плану]], [[01_Evaluation Exemplars]], [[00_Дизайн дослідження ПЗ5 і концепція ПЗ6]], [[mkm/pz7/00_init/Top Relevant Sources|Top Relevant Sources]], [[Assumption Test]]

### 02a. Перша формалізована GQM-таблиця (`G1`–`G3`, 19 метрик)
- **Що додалося:** побудовано першу повну таблицю GQM за шаблоном Basili (`G1`–`G3`, 9 питань, `Met-01`–`Met-19`) із прив’язкою до характеристик якості `ISO/IEC 25010:2023` і винесеними над таблицею формулюваннями цілей.
- **Що змінилося:** виявлено потребу додати явну спростовувану діагностичну гіпотезу для `G1` та провести окремий аудит кожної мети на конструктні й статистичні прогалини.

---

> DATE: 2026-12-20
> gemini-4-neon-high
> Gemini
> Additional: mb
> Tags: AI, pz7, gqm, evaluation
> Related: [[02b-G1_GQM Reviewer]], [[02b-G2_GQM Reviewer]], [[02b-G3_GQM Reviewer]], [[00_Чернетка GQM і плану]], [[03_GQM-Updated]]

### 02b. Окреме рецензування цілей `G1`, `G2`, `G3` (`GQM Reviewer`)
- **Що додалося:** три цільові аудити (`02b-G1`, `02b-G2`, `02b-G3`), які виявили критичні конструктні ризики: розмивання `SLO_viol` і $R_{\text{native}}$ номінальним трафіком, брак gate-перевірки функціональної коректності, «сліпу» JNI-пам’ять поза `NMT` ($\Delta M_{\text{blind}}$), змішування продуктових метрик зі статистичною методологією (`Met-19`) і недостатню формалізацію 4D Парето/абляцій.
- **Що змінилося:** сформовано перелік точкових правок для переходу до оновленої GQM-моделі.

---

> DATE: 2026-12-20
> Tags: pz7, gqm, evaluation
> Related: [[03_GQM-Updated]], [[02b-G1_GQM Reviewer]], [[02b-G2_GQM Reviewer]], [[02b-G3_GQM Reviewer]], [[00_Чернетка GQM і плану]], [[01_Evaluation Exemplars]], [[Protocol]]

### 03. Оновлена GQM-модель (`25` продуктових метрик + гіпотези)
- **Що змінилося:** інтегровано всі зауваження `02b-G1..G3` — модель розширено до **25 продуктових метрик** (`≤ 3` на питання; `9` «так», `16` «частково», `0` «ні»), а `Met-19` винесено з продуктових метрик у розділ статистичного протоколу.
- **Що додалося:** зафіксовано спростовувані гіпотези `H_diag`, `H_mech`, `H_pareto`, `H_bound`, обов’язковий gate функціональної коректності (контрольні суми, 0 `SIGSEGV`, 0 витоків `FFM`-слабів), прив’язку `SLO_viol` та $R_{\text{native}}$ строго до фази сплеску, 3-точковий зріз `H3` і критерій $\Delta J$ на сітці меж.

---

> DATE: 2026-12-20
> gemini-4-neon-high
> Gemini
> Tags: AI, pz7, evaluation
> Related: [[04_Baseline Fairness Check]], [[mkm/pz7/00_init/Strategy|Strategy]], [[Protocol]], [[03_GQM-Updated]], [[01_Evaluation Exemplars]], [[mkm/pz7/00_init/Top Relevant Sources|Top Relevant Sources]], [[Assumption Test]]

### 04. Аудит чесності бейзлайнів (`Baseline Fairness Check`) та оновлення [[mkm/pz7/00_init/Strategy|Strategy]]
- **Що додалося:** перевірка всіх 5 бейзлайнів і 11 критичних аргументів рецензента з верифікацією за корпусом (`A14`, `A17`, `A26`, `A27`, `A31`, `A35`, `A43`, `A52`, `A53`, `A66`, `A80`, `A82`, `A108`, `D02`) і фактичним кодом `StaticBulkheadGate.java`.
- **Що змінилося:** заповнено та точково виправлено [[mkm/pz7/00_init/Strategy|Strategy]] і [[Protocol]] — `newFixedThreadPool` замінено на **`BoundedFixedThreadPool`** (`ArrayBlockingQueue(Q)` + `AbortPolicy`), зафіксовано *fail-fast* `Semaphore.tryAcquire()`, конфігурацію `ExpandedCarrierPool` парою `parallelism=M + maxPoolSize=M`, додано 3-ю абляцію **`M1-no-conformal`**, зафіксовано `MALLOC_ARENA_MAX=4` і відсутність `synchronized` на критичному шляху стенда.

---

> DATE: 2026-12-20
> gemini-4-neon-high
> Gemini
> Additional: mb, cross-memory: off
> Tags: AI, pz7, statistics, evaluation
> Related: [[05_Statistical Plan Consultant]], [[Analysis Plan]], [[Protocol]], [[03_GQM-Updated]], [[Assumption Test]], [[08_Прототип]]

### 05. Консультація зі статистичного плану (`Statistical Plan Consultant`) та синхронізація [[Analysis Plan]] і [[Protocol]]
- **Що додалося:** формалізовано односторонній пороговий статистичний дизайн у [[Analysis Plan]] (лог-відношення $d_r = \ln(\text{M1}/\text{Base})$ проти $\delta_0 = \ln(\text{поріг})$, $D_r$ для `SLO_viol`, кластерний BCa-бутстреп, **Intersection–Union Test (IUT)** + поправка Холма–Бонферроні на `m = 6` сімей, двоетапна ієрархічна агрегація + *worst-case scenario check*, межа Клоппера–Пірсона для 0 витоків, `G*Power`-перевірка).
- **Що змінилося:** усунено 6 розбіжностей між попереднім планом і рецензією; у [[Protocol]] (усі 9 розділів) додано обов’язковий **5-прогінний дисперсійний пілот** перед Етапом 3 (через малий запас `H2` `+0.1 п.п.` у Спайку №1), `10` форків `JMH`, покрокову процедуру `PROC-01`–`PROC-10` та оновлений машинний бюджет (`35–65 год`, фінансові витрати `0`).

---

> DATE: 2026-12-20
> gemini-4-neon-high
> Gemini
> Additional: mb, cross-memory: off
> Tags: AI, pz7, methodology, evaluation
> Related: [[06_Methodology Reviewer]], [[Threats]], [[LLM Reporting]], [[Data & Ethics]], [[Protocol]], [[Analysis Plan]]

### 06. Методологічне рецензування (`Methodology Reviewer`) та фіналізація загроз, LLM-звітності й `Data & Ethics`
- **Що додалося:** зовнішній критичний огляд рівня ICSE/FSE у [[06_Methodology Reviewer]] — виокремлено **32 атомарні загрози валідності** (5 класів) і 3 пріоритетні правки до запуску Етапу 3 (узгодження рівня довіри CI з поправкою Холма–Бонферроні при `m = 6`, ізоляція `VmHWM` для `H3` в окремих свіжих JVM, пререєстрація однієї підтверджувальної метрики на абляцію та правила відбору `12–15` сценаріїв).
- **Що змінилося:** завершено три фінальні документи ПЗ7:
  - [[Threats]] — додано розбори ефекту наглядача, *Arch Linux* і синтетичного навантаження, зведений реєстр 32 загроз та 3 пріоритетні правки;
  - [[LLM Reporting]] — оформлено 10 пунктів звітності ШІ (усі частини без ШІ прямо позначено як «В цій частині ШІ не використовується»);
  - [[Data & Ethics]] — зафіксовано джерела й ліцензії, відсутність ПДн і учасників, технічну санітизацію, локальне зберігання, межі передачі в зовнішні LLM та склад відкритого пакета `ACM SIGSOFT`.


# ПЗ 8

> DATE: 2026-12-21
> Auto
> Notebook LLM
> Additional: mb+
> Tags: AI, pz8
> Related: [[01_Artifact Inventory]], [[Change Log]], [[Method Map]], [[mkm/pz5/00_init/Apparatus|Apparatus]], [[Концептуальна модель артефакту]], [[Protocol]], [[LLM Reporting]]

### 01. Інвентаризація артефактів ПЗ1–ПЗ7 за структурою ПЗ8 (`Artifact Inventory`)
- **Що отримано:** повна матриця покриття 12 розділів МВ ПЗ8 артефактами ПЗ1–ПЗ7; виявлено ключові міжфазові розбіжності (застарілі `AIMD`/`A26` і `D03` у ПЗ4–ПЗ5, стара формула $V_L / V_{zah}$ vs $V_L / N_{\text{native}}$, 4 vs 5 бейзлайнів, 3D vs 4D Парето, Манна–Уїтні vs кластерний BCa-бутстреп, `104` vs `102` записів у `LLM Reporting`) та відсутні елементи (EN-назва теми, потенційний науковий керівник, аргументація актуальності за Тулміном, календарний план, реєстр ризиків, конкретна конференція апробації, бібліографія за ДСТУ).
- **Що відкинуто:** пропозиція включати результати ще не виконаного Спайку №2 (зафіксовано як майбутні етапи плану) та редагування історичних артефактів ПЗ1–ПЗ3.

Промпт:

```
Використовуй лише джерела блокнота.
Для кожного розділу плану (1–12 за структурою з МВ ПЗ8) визнач:
1. які артефакти ПЗ1–ПЗ7 містять потрібний матеріал (назва джерела,
   посилання);
2. де між артефактами є суперечності (наприклад, різні формулювання
   RQ у ПЗ5 і ПЗ7; різні базові лінії);
3. яких даних бракує.
Враховуй, що деякі посилання працють лише в сховищі знань Obsidian.

Таблиця «Розділ | Джерела | Суперечності | Бракує».
```

---

> DATE: 2026-12-21
> Auto
> Notebook LLM
> Additional: abt
> Tags: AI, pz8
> Related: [[01a_Change Log]], [[Change Log]], [[09_Final PZ4 Synthesis]], [[04_Solution Core]], [[mkm/pz5/00_init/Apparatus|Apparatus]], [[Концептуальна модель артефакту]], [[LLM Reporting]]

### 01a. Атомарний план синхронізації опорних файлів ПЗ4–ПЗ7 (`Change Log`)
- **Що отримано:** 4-кроковий план і таблиця з 9 точкових правок (`CH-01`–`CH-09`), взятих у роботу й деталізованих у [[Change Log]] (`CH-01a/b`–`CH-09`): очищено ядро рішення від `A26`/`D03`/`A24`/`A93`, синхронізовано [[mkm/pz5/00_init/Apparatus|Apparatus]] і [[Концептуальна модель артефакту]] з ПЗ7, перераховано фактичні `111` записів журналу (`106` ШІ + `5` ручних) у [[LLM Reporting]].
- **Що відкинуто:** нічого з 9 правок не відкинуто; підтверджено рішення не змінювати первинні артефакти ПЗ1–ПЗ3 та старі сліди рецензування.

Промпт:

```
Розроби атомарний план для точкових змін в ключвоих файлах із кожної пз. Софрмуй таблицю точкових змін.
```

---

> DATE: 2026-12-22
> gemini-4-neon-high
> Gemini
> Additional: mb
> Tags: AI, pz8
> Related: [[02_Toulmin Stress Test]], [[Toulmin Actuality]], [[Threats]], [[04_Baseline Fairness Check]], [[08a_Forecast Evidence Builder]]

### 02. Стрес-тест аргументації актуальності й прогнозу за Тулміном (`Toulmin Stress Test`)
- **Що отримано:** виявлено слабкі ланки в усіх 4 аргументах Тулміна — завищені кваліфікатори («Справедливо», «Висока обґрунтованість», «Суворо необхідно»), самопосилання на `[[Protocol]]`/`[[Analysis Plan]]` у підкріпленні, недоведену на етапі актуальності обіцянку про зняття компромісу через `M1 + DP5`, плутанину порогу `≥ 150–200 мс` (тривалість сплеску, а не одиничного виклику) та змішування ретроспективного вікна даних (`2022–2026 рр.`) з майбутнім горизонтом прогнозу. Усі правки внесено до [[Toulmin Actuality]].
- **Що відкинуто:** варіант повного вилучення зворотних викликів (`upcalls`) із предметної області (їх прибрано з пілотного твердження, але збережено як об’єкт прямої перевірки в `RQ1`).

Промпт:

```
ROLE
Виступай як опонент на захисті, який перевіряє аргументацію актуальності.

INPUT
Аргументи актуальності за Тулміном:
[Таблиця 4 аргументів актуальності й прогнозу за схемою Тулміна — див. [[02_Toulmin Stress Test]]]

TASK
1. Для кожного аргументу знайди найслабшу ланку (дані, обґрунтування,
   підкріплення).
2. Перевір, чи кваліфікатор відповідає силі даних (не «однозначно»
   там, де одне джерело).
3. Сформулюй найсильніше заперечення, яке прозвучить на захисті.
4. Перевір прогноз: чи є тенденція, рушій, умова і горизонт.

RULES
Не додавай нових даних і джерел. Не переписуй аргументи.

OUTPUT
Таблиця «Аргумент | Слабка ланка | Заперечення | Що посилити».
```

---

> DATE: 2026-12-22 — 2026-12-23
> Antigravity CLI (Gemini)
> Additional: abt
> Tags: AI, pz8, report
> Related: [[Change Log]], [[Toulmin Actuality]], [[Calendar, Risks]], [[Protocol]]

### CLI-1. Ітеративна збірка, стиснення та редактура звіту ПЗ8 (`pz8/report/body.tex`, `nure.cls`)
- **Основна ціль:** сформувати компактний, безповторний і фактологічно чистий план дослідження у LaTeX (скіли `clear-writing` та `context-compression-strategies`), видалити *buzz-words*, дублювання гіпотез/метрик/обмежень і виправити дефекти верстки PDF.
- **Що отримано:**
  - написано розділ «Очікувані результати і план апробації» (прив’язка до відхилення $H_{0,1}\text{--}H_{0,3}$ та конференції ХНУРЕ «Радіоелектроніка та молодь у XXI столітті»);
  - стиснено звіт із `43` до `24` сторінок (основний текст — `15` сторінок): Паспорт (`1,5` с., куди винесено єдині повні формулювання `H1–H3`, `-Xms/-Xmx` і `MALLOC_ARENA_MAX=4`), Актуальність (`0,5` с.), Прогноз (`0,5` с.), Проблема (дослівно `REV 5`), Синтез корпусів, Прогалина, Позиціювання (1 абзац), Методологічна карта (1 сторінка), Артефакт (зведені `tab:m1-arch` і `tab:spike1-results`), План оцінювання (компактні GQM, `tab:protocol-steps`, 1 абзац бейзлайнів, 4-рядкова `tab:stat-plan`, 2 головні загрози валідності), Календарний план і Реєстр ризиків;
  - у `nure.cls` перевизначено `\fancypagestyle{plain}` — усунено появу номера сторінки внизу по центру на с. 8 та приклеювання рядків біля заголовків.
- **Що відкинуто:** громіздкі дублюючі таблиці (25-рядкова `tab:gqm-metrics`, 32-рядковий реєстр загроз, окремі таблиці бейзлайнів і абляцій, внутрішні коди `Met-*`, `Q*`, `Т1–Т5`), а також проміжне рішення відкласти формулу $J(s)$ «на потім» (згодом формулу повернуто в текст).

Ключові промпти сесії (послідовно за блоками):

```
1. На основі очікуваних результатів із гіпотез H1–H3 @[pz7/00_init/Protocol.md] напиши короткий розділ «Очікувані результати і план апробації» (0,5 с., конференція «Радіоелектроніка та молодь у XXI столітті»).
2. На основі повних розділів Паспорт, Актуальність, Прогноз розвитку, Проблема (verbatim REV 5), RQ/Гіпотези, Синтез трьох корпусів, Прогалина, Позиціювання, Методологічна карта й Артефакт у @[pz8/report/body.tex] виконай поетапне стиснення за скілами clear-writing та context-compression-strategies: прибрати buzz-words, повтори та висячі коди, залишити лише підтверджені джерелами факти, винести основні гіпотези H1–H3 лише в Паспорт.
3. Спростити План оцінювання (GQM без зайвих кодів і таблиці-дубліката; Стратегію звести в 1 таблицю FEDS + PROC; Базові лінії й абляції -- у стислий перелік; Статистичний план -- у компактну таблицю; Загрози валідності -- в 1 абзац про десктопний стенд vs NUMA і вузьку стелю Goodput), Календарний план і Реєстр ризиків.
4. Виправити верстку в @[nure.cls] (приклеювання рядків до заголовків і нижній номер сторінки на с. 8).
```

---

> DATE: 2026-12-23
> gemini-4-neon-high
> Gemini
> Additional: mb+
> Tags: AI, pz8
> Related: [[03_Committee Chair Coherence Check]], [[Coherence Check]], [[Calendar, Risks]]

### 03. Аудит узгодженості плану з позиції голови комісії (`Committee Chair Coherence Check`)
- **Що отримано:** 17 зауважень (6 критичних, 8 важливих, 3 дрібні), за підсумками яких у [[Coherence Check]] зафіксовано й реалізовано 17 точкових правок у звіті: додано прив’язку `розд. 1–4 МКР` у `tab:method-map`, розмежовано **наукову новизну** і **прикладну цінність**, виправлено мапінг `G2 (RQ2–RQ3)`, повернуто операційні метрики `H1–H3` і формулу $J(s)$ у `7.1`, додано 4D `HV` і декомпозицію дисперсії $R^2$/VIF у `tab:stat-plan`, розвантажено Етап 2 і перенесено тези на квітень 2027 (`КТ-03, 09.04`), вилучено `A108` із тези про JEP 491, прибрано незадекларовані `$H_{\text{diag}}/H_{\text{mech}}/H_{\text{pareto}}/H_{\text{bound}}$`, додано тригери Плану Б і ризик `R8`, прибрано `\nocite{*}` у `bibliography.tex` (рівно `43` процитовані джерела) та додано правила використання ШІ на 2027–2028 рр. у `ai-declaration.tex`.
- **Що відкинуто (3 непідтверджені/надлишкові зауваження):** згадка про абревіатуру «ІШІ» (0 входжень у `.tex` — артефакт OCR PDF у NotebookLM), перейменування реальних технічних ідентифікаторів моделей із журналу (`gemini-4-neon`, `gemini-3.8-flash` — виправлено лише описку `claue → claude`), винесення класичних методологічних праць (March & Smith, Peffers et al., Basili et al., Stol & Fitzgerald) у список літератури (залишено як внутрішньотекстові посилання).

Промпт:

```
ROLE
Виступай як голова екзаменаційної комісії з інженерії програмного
забезпечення.
INPUT
План магістерського дослідження main.pdf
TASK
Перевір, що:
1. кожне твердження актуальності має джерело;
2. кожне RQ має завдання, метод, дані і розділ роботи;
3. кожна гіпотеза має метрику з плану оцінювання;
4. кожен пункт новизни має спосіб перевірки і не є прототипом;
5. артефакт відповідає RQ2, а план оцінювання — RQ3;
6. кожен ризик має план реагування;
7. календар реалістичний;
8. декларація ШІ узгоджується з описом методів (якщо в методах
   згадано LLM, вона є в декларації).
RULES
Не переписуй план. Не додавай джерел.
OUTPUT
Перелік проблем за пріоритетом (критична / важлива / дрібна)
з посиланням на розділ.
```

---

> DATE: 2026-12-23
> gemini-4-neon-high
> Gemini
> Additional: mb+
> Tags: AI, pz8
> Related: [[04_Examination Board Simulator]], [[Q&A]], [[Coherence Check]]

### 04. Симуляція запитань екзаменаційної комісії (`Examination Board Simulator`)
- **Що отримано:** 12 складних скептичних запитань комісії за 6 категоріями (новизна — 3, дані — 2, оцінювання — 2, обмеження і ризики — 2, використання ШІ — 2, методологічна карта — 1); на їх основі створено таблицю відповідей простою мовою у [[Q&A]] з посиланнями на артефакти й першоджерела.
- **Що відкинуто:** жодного запитання не відкинуто (опрацьовано `12/12`); зауваження в питанні №7 про відсутність формули $J(s)$ знято поверненням готової формули в `body.tex` (із явним застереженням про доопрацювання складової пам’яті $q_{\text{mem}}$ до повної реалізації).

Промпт:

```
ROLE
Ти -- член екзаменаційної комісії, який вперше бачить цю роботу.
Ти уважний, скептичний і доброзичливий.
INPUT
План дослідження: main.pdf
TASK
Постав 12 найскладніших запитань: новизна (3), дані (2),
оцінювання (2), обмеження і ризики (2), використання ШІ (2),
перевірка розуміння конкретного рішення в методологічній карті (1).
RULES
Не давай відповідей і підказок.
OUTPUT
Нумерований список запитань із позначкою категорії.
```

---

> DATE: 2026-12-23
> Antigravity CLI (Gemini + Web Search)
> Additional: abt
> Tags: AI, pz8, report, defense, presentation
> Related: [[Coherence Check]], [[Q&A]], [[03_Committee Chair Coherence Check]], [[04_Examination Board Simulator]]

### CLI-2. Впровадження правок аудиту, підготовка Q&A, презентації та перевірка EU AI Act (`Digital Omnibus 2026`)
- **Основна ціль:** закрити всі підтверджені зауваження аудиту голови комісії у звіті ПЗ8, підготувати зрозумілі відповіді на запитання комісії, сформувати зміст і структуру 10-слайдової презентації (включно з оцінкою відповідності Регламенту ЄС про ШІ з урахуванням `Digital Omnibus 2026`), синхронізувати `presentation.tex` і зафіксувати журнал ПЗ8.
- **Що отримано:**
  - проаналізовано [[03_Committee Chair Coherence Check]], внесено всі 17 підтверджених правок у `body.tex`, `bibliography.tex` і `ai-declaration.tex`, зафіксовано таблицю змін у [[Coherence Check]] та повернуто формулу критерію якості $J(s)$ (у `7.1` і рядок у `tab:spike1-results`) з чіткою вказівкою на доопрацювання $q_{\text{mem}}$ до повної реалізації; зібрано чистий `main.pdf` (`24` с., `43` джерела, `0` помилок);
  - створено й переписано простою мовою таблицю 12 відповідей у [[Q&A]] на базі [[04_Examination Board Simulator]];
  - підготовлено слайдові блоки для презентації (Об’єкт, Предмет, Галузь, Проблема, Мета, 3 вимірювані цілі, пояснення `Max RSS`/`NMT`/`Buffer`/`Heap`, Враховані межі та обмеження, стислі Висновки);
  - виконано веб-перевірку **Digital Omnibus on AI (Регламент ЄС 2026/1744, чинний із 27.07.2026)** і сформовано правову позицію для слайда 9: артефакт M1 — *Out of Scope* (не є ШІ за ст. 3(1) + науковий виняток ст. 2(6)), а чинні без відтермінування вимоги прозорості ст. 50 і ст. 4 закриті Декларацією ШІ та журналом дослідження;
  - оновлено `pz8/report/presentation.tex` під 10 слайдів із `imgs/presentation.pdf` та виявлено 4 дрібні одруківки у слайдах 6–9; актуалізовано [[Research Log]].
- **Що відкинуто:** 3 непідтверджені зауваження аудиту комісії (`ІШІ`, перейменування моделей, бібліографія класиків), а також початкова версія висновку для слайда 10, перевантажена повтором уже відомих обмежень (замінено фокусом на досягнуті результати прототипу та кроки повної реалізації).

Ключові промпти сесії:

```
1. Проаналізуй критику в @[pz8/01_notebook_llm/03_Committee Chair Coherence Check.md], знайди невідповідності в @[pz8/report/body.tex], внеси підтверджений план (clear-writing) і зафіксуй атомарні зміни в @[pz8/00_init/Coherence Check.md].
2. Запиши в @[pz8/00_init/Q&A.md] відповіді на 12 запитань із @[pz8/01_notebook_llm/04_Examination Board Simulator.md] і перепиши їх простішою мовою.
3. Поверни вже готовий критерій оцінки якості J(s) у @[pz8/report/body.tex] і таблицю tab:spike1-results із чіткою вказівкою, що його треба доопрацювати до повної реалізації; додатково стисни план (варіант А).
4. Підготуй стислі формулювання для презентації: Об’єкт, Предмет, Галузь, Проблема, Мета, 3 вимірювані цілі, пояснення Max RSS/NMT/Buffer, Враховані основні межі та обмеження, короткі Висновки з акцентом на отримані результати прототипу, та аналіз відповідності артефакту EU AI Act із урахуванням Digital Omnibus 2026.
5. Виправ назви слайдів і кількість у @[pz8/report/presentation.tex] під наявну презентацію та запиши промпти ПЗ8 у @[Research Log.md].
```