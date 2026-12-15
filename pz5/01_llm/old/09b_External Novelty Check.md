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
  - "[[09_Novelty Stress Test]]"
  - "[[old Traceability]]"
  - "[[old Method Map]]"
  - "[[Research Log]]"
---

# PROMPT

```
@[pz5/01_llm/09_Novelty Stress Test.md]

Для пункту з рівнем «вперше запропоновано» виконайте ручну перевірку поза корпусом: Semantic Scholar або Asta Paper Finder за ключовими словами пункту, фільтр 2025–2026. Результат має бути записаний у журнал.
```

# RESULT

## 1. Об’єкт перевірки (Пункт 1 — `[Вперше запропоновано]`)

> **Формулювання (уточнене за [[09_Novelty Stress Test]]):**
> «[Вперше запропоновано] метод покласово-чутливої (*class-aware*) внутрішньо-JVM ізоляції та адаптивного керування конкурентністю на нативній межі (`JNI`, `Panama FFM`, *upcalls*) для віртуальних потоків (`JDK 21`–`25`), який, на відміну від глобально-агрегованих регуляторів класичних пулів і методів із модифікацією ОС або ручною розміткою скасування, поєднує подієвий AIMD із конформним запасом безпеки, раннім *backpressure* та роздільним моніторингом $P_{99}$ швидких I/O-запитів і нативного класу, що запобігає ефекту *composition masking* і захищає пул носіїв без змін у JVM/ОС.»

## 2. Методика зовнішньої перевірки (`2025–2026`)

- **Фільтр за роками:** `2025–2026`.
- **Джерела пошуку:**
  1. Веб-пошук із пріоритетом `semanticscholar.org` та академічних баз (`arXiv`, `ACM DL`, `IEEE Xplore`) за ключовими словами Пункту 1.
  2. Прямий пошук через відкритий **OpenAlex API** (`filter=publication_year:2025-2026`, що індексує Crossref, Semantic Scholar, ACM, IEEE, arXiv, Zenodo).
- **Технічне обмеження:** прямий анонімний запит до `api.semanticscholar.org/graph/v1/paper/search` повертав `HTTP 429 Too Many Requests` без API-ключа, тому кількісні зрізи та верифікацію DOI виконано через OpenAlex API у поєднанні з веб-пошуком по `semanticscholar.org`.

## 3. Результати пошуку за запитами (`2025–2026`)

| Система / запит (`2025–2026`) | Знайдено робіт | Найближчі знайдені публікації | Чи загрожує Пункту 1 |
| --- | --- | --- | --- |
| OpenAlex: `virtual threads JVM pinning JNI FFM` | **0** | — | **Ні** (перетин порожній) |
| OpenAlex: `conformal prediction AIMD concurrency control tail latency JVM` | **0** | — | **Ні** (перетин порожній) |
| OpenAlex: `"Foreign Function" "virtual threads" Java` | **9** | Оглядові книги/статті про Java 22–25 (напр., *Java 25 and Beyond*, Apress 2026, `10.1007/979-8-8688-2385-5`) | **Ні** (немає методу ізоляції чи регулювання конкурентності) |
| OpenAlex: `"virtual threads" pinning Java` | **29** | *Choosing a Concurrency Model for Agentic AI Orchestration in Java...* (Zenodo 2026, `10.5281/zenodo.21861975`); *Million-Request Java* (Zenodo 2025, `10.5281/zenodo.20666234`); *virtual threads VS ForkjoinPool* (Zenodo 2026, `10.5281/zenodo.18291774`) | **Ні** (емпіричне порівняння моделей конкурентності без нативної межі `JNI`/`FFM` і без *class-aware* контролера) |
| OpenAlex + Web (`semanticscholar.org`/`arXiv`): `virtual threads JVM backpressure adaptive concurrency control` | **32** | *Dispatch Control for Priority-Based, Multi-Tenant Workflows under Multi-Resource External Rate Limits* (`arXiv:2611.02926`, 2026); *Monitor, Mitigate, Moderate: Backpressure in Stream Benchmark Generators* (*ACM/SPEC ICPE*, `10.1145/3777911.3800700`, 2026) | **Ні** (інший домен: зовнішні multi-tenant rate limits та потокові генератори бенчмарків, не JVM Virtual Threads + `JNI`/`FFM`) |
| OpenAlex + Web (`semanticscholar.org`/`arXiv`): `virtual threads JVM class-aware tail latency P99` | **36** | *TwinString: Preserving String Semantics with Off-Heap Data on the JVM* (*PACMPL*, `10.1145/3839503`, 2026); *Towards Runtime-Aware Observability for Java Virtual Threads* (`arXiv:2611.14999`, 2026 — уже зафіксована як виключений препринт `A04` у `00_master_table.md`) | **Ні** (off-heap представлення рядків і eBPF/USDT-спостережуваність без методу ізоляції чи адаптивного регулятора конкурентності) |

## 4. Висновок

Прямих загроз науковій новизні **Пункту 1 (`[Вперше запропоновано]`)** поза сформованим корпусом у публікаціях **2025–2026** років **не виявлено**:
- точні перетини ключових понять Пункту 1 дають **0** публікацій;
- після усунення *monitor pinning* (`JEP 491`, JDK 24–25) інженерні й академічні джерела підтверджують збереження закріплення потоків-носіїв саме на нативній межі (`JNI`, `Panama FFM`), але обмежуються рекомендаціями статичного винесення задач у платформенні пули чи базових семафорів;
- заявлений рівень **«вперше запропоновано»** є обґрунтованим і підтвердженим, а результат зафіксовано у [[Research Log]].
