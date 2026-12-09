---
Date: 2026-12-09
tags:
  - AI
Service: ChatGPT
Model: Auto-Thinking
Relevance:
Additional:
  - mb
  - "mcp: Wiley Scholar Gateway"
Related:
---

# PROMPT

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

# RESULT

## **RQ-L2 — Wiley Scholar Gateway results**

Partial evidence

One relevant empirical systems study was identified. However, the retrieved evidence does not establish a complete comparison of P95/P99 latency, throughput, and Heap/RSS across the requested isolation patterns.

**Search provenance:** Wiley Scholar Gateway · Dedicated worker-pool isolation query · 20 passages · 13 unique articles · 2020–2026.

### **1. Relevant study**

|Title|Authors|Year|Venue|DOI or arXiv ID|Study type|Relevance / finding (direct quotation)|
|---|---|---|---|---|---|---|
|[The Cache Oracle: Preemptive Request Dispatching for I/O-Asymmetric Serverless Databases](https://doi.org/10.1002/cpe.70470?utm_source=chatgpt.com)|Ahmadpanah, S. H., Mirabi, M., Sobhanloo, S., & Bayati, M.|2025|_Concurrency and Computation: Practice and Experience_|[10.1002/cpe.70470](https://doi.org/10.1002/cpe.70470?utm_source=chatgpt.com)|Empirical systems evaluation; peer-reviewed research article|“The ABasestyle system improved performance by separating I/Obound work, reducing Tenant A's P99 latency during the burst to 4.2ms”|

**Why it matters:** This is the closest match to dedicated worker-pool isolation. Its returned evaluation passage compares a unified worker pool with approaches separating I/O-bound work and reports P99 latency under workload interference.

**Limitations of the retrieved evidence:**

- The application is a serverless database system, not an explicitly identified JVM application.
- The retrieved passage reports P99 latency, but does not provide corresponding Heap/RSS measurements.
- It does not provide sufficient throughput comparisons to establish the complete throughput–memory trade-off.
- No semaphore-bulkhead study with the required combined measurements was verified.
    

### **2. Screening outcome**

|Research pattern|Evidence found|Assessment|
|---|---|---|
|Semaphore bulkhead|No directly qualifying study verified|Not established|
|Dedicated worker pools|The Cache Oracle (2025)|Partial match|
|Blocking/nonblocking pool separation|The Cache Oracle (2025)|Partial match|
|JVM carrier-pool scaling|No qualifying study verified|Not established|
|Admission control|Related studies surfaced, but no verified direct match|Not established|
|Heap/RSS trade-offs|No qualifying measurement verified|Evidence gap|
|P95/P99 versus throughput|P99 evidence in one study; combined comparison incomplete|Partial evidence|

I would therefore classify the result as **one partial match, with no confirmed full-scope study** from the retrieved evidence.

### **3. Search queries sent to Scholar Gateway**

The following distinct successful search formulations were submitted:

**Query 1 — Broad formulation**

> For high-concurrency server applications and JVM or Linux runtimes under mixed I/O and blocking workloads, what peer-reviewed empirical or systems studies published from 2020 through 2026 evaluate in-process thread-pool isolation, dedicated worker pools, bounded concurrency, or backpressure for protecting critical-path P95 or P99 tail latency, and report throughput and heap or resident-memory trade-offs? Exclude LLM or GPU serving and external message brokers.

**Query 2 — Bulkheads and admission control**

> In Java or other high-load server applications, what peer-reviewed empirical studies from 2020 through 2026 evaluate semaphore bulkheads, admission control, bounded queues, or concurrency limits as in-process backpressure mechanisms, specifically measuring P95 or P99 latency under overload and their effects on throughput and memory use?

**Query 3 — JVM scheduling**

> What peer-reviewed systems studies from 2020 through 2026 measure JVM thread-pool isolation, dedicated blocking versus non-blocking worker pools, virtual-thread carrier-pool sizing or scaling, and scheduler behavior under mixed I/O and blocking workloads, including tail latency, throughput, heap, or RSS trade-offs?

**Query 4 — Narrow JVM formulation**

> Which peer-reviewed empirical studies published in 2020–2026 evaluate Java Virtual Machine (JVM) thread-pool sizing, virtual-thread carrier-thread scheduling, or separate worker pools for blocking tasks in high-concurrency server applications, and explicitly report P95/P99 latency alongside throughput and heap or resident-set-size memory?

**Query 5 — Narrow semaphore formulation**

> What peer-reviewed empirical studies published from 2020 through 2026 evaluate semaphore bulkhead isolation, concurrency limits, admission control, or bounded work queues inside a Java or JVM server process under overload, and measure tail response latency, throughput, and memory overhead?

**Query 6 — Dedicated worker-pool formulation**

> Which peer-reviewed systems or empirical studies from 2020 through 2026 compare dedicated worker pools, separate blocking and nonblocking executors, or in-process thread-pool isolation in high-concurrency server applications, with measurements of P95/P99 latency, throughput, and heap or resident memory?

An additional attempted search was blocked because the query allowance had been exhausted. The two subsequent exact-paper searches were also blocked and did not execute.

### **4. Gateway access limitation**

Free query allowance exhausted

The Scholar Gateway usage endpoint reported:

- Queries used: **30 / 30**
- Queries remaining: **0**
- Reset date: **1 January 2027**
    

The Gateway returned:

> You've used up your free Wiley Scholar Gateway queries. Your usage resets on 1 January 2027.

[Wiley Scholar Gateway — access plans](https://www.wiley.com/en-us/research/products/wiley-scholar-gateway/pricing-and-plans?utm_source=chatgpt.com)

**Final assessment:** The Cache Oracle (2025) is worth retaining as a candidate for the dedicated-pool and P99-latency portion of RQ-L2. The available Scholar Gateway evidence is insufficient to establish JVM-specific results or the requested Heap/RSS and throughput trade-offs. I have not supplemented the results with papers from other sources.

_Results retrieved by Wiley Scholar Gateway. Summary generated by AI — verify claims against source documents._ [_Content coverage information_](https://support.scholargateway.ai/s/article/Available-Content?utm_source=chatgpt.com)_._