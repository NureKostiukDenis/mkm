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

# RESULT
**not found**

The Wiley Scholar Gateway searches did not identify a study sufficiently relevant to the complete review question.

No qualifying studies identified

### **Search results**

|Search|Unique articles returned|Eligible studies|
|---|---|---|
|Queueing models and adaptive thread-pool control|0|0|
|Virtual threads, carrier-pool sizing and native-call pinning|13|0|
|Feedback controllers and stability guardrails|Results returned, mostly unrelated|0|
|Adaptive concurrency limits and oscillation prevention|0|0|

### **Queries sent to Wiley Scholar Gateway**

**1. Broad formulation — queueing and adaptive control**

Formal queueing models and adaptive concurrency-control algorithms experimentally evaluated to stabilize in-process server thread pools under non-stationary workloads, emphasizing feedback control, dynamic pool sizing, stability guarantees, oscillation prevention, P95/P99 latency and runtime overhead.

**2. Narrow formulation — JVM and Project Loom**

Java Virtual Threads, carrier-thread pool sizing, carrier pinning caused by blocking native calls or callbacks, adaptive scheduling, JDK 21–25, JNI, Foreign Function and Memory API, tail latency, throughput, Heap/RSS and Native Memory Tracking.

**3. Broader formulation — control theory**

Feedback controllers, queueing-theoretic pool sizing, adaptive concurrency limits and stability guardrails for server request-processing pools under bursty or non-stationary workloads, including oscillation prevention and control-loop overhead.

**4. Narrow formulation — explicit stability mechanisms**

Adaptive concurrency limits and feedback control for in-process server executors, including AIMD, gradient controllers, dynamic pool sizing, hysteresis, damping, cooldowns and saturation guardrails.

### **Conclusion**

No qualifying bibliography can be constructed from the retrieved Wiley records without introducing unsupported or out-of-scope papers.

A useful next step would be to repeat the search with dedicated coverage of Project Loom carrier scheduling and control-theoretic concurrency algorithms.