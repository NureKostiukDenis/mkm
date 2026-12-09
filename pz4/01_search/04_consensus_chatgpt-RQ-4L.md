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

# RESULT

The Wiley search returned **three relevant but adjacent studies**. None directly evaluates the complete target setup: high-concurrency JVM servers using virtual threads, carrier-thread pinning, JNI or Panama FFM, and fixed Heap/RSS budgets. The available evidence is useful for individual parts of a reproducible measurement methodology, but it does not establish an end-to-end procedure for that stack.

## **Retrieved studies**

| Title                                                                                 | Authors                                           | Year | Venue                                                        | DOI                                                                           | Study type                                         | One-sentence relevance                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------------------------- | ------------------------------------------------- | ---- | ------------------------------------------------------------ | ----------------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| *Algorithms for generating small random samples*                                      | V. A. Cicirello                                   | 2024 | *Software: Practice and Experience*, 55(2), 298–306          | [10.1002/spe.3379](https://doi.org/10.1002/spe.3379?utm_source=chatgpt.com)   | Experimental algorithm study using JMH             | Provides a concrete JVM microbenchmark protocol: five 10-second warm-up iterations, five measurement iterations, and “99.9% confidence intervals”; it also reports shutting down applications and disabling background processes to reduce interference. It is not a concurrent-server benchmark.                               |
| *Strategies and software support for the management of hardware performance counters* | S. Carnà, R. Marotta, A. Pellegrini, & F. Quaglia | 2023 | *Software: Practice and Experience*, 53(10), 1928–1957       | [10.1002/spe.3236](https://doi.org/10.1002/spe.3236?utm_source=chatgpt.com)   | Linux tooling and experimental overhead evaluation | Evaluates Linux hardware-performance-counter collection and profiling overhead, including tracepoints and kprobes under CPU-, I/O-, and syscall-intensive stress workloads; it states, “All the results are averaged over five different runs.” This is relevant to OS-level measurement perturbation, but is not JVM-specific. |
| *Deep Analysis of Containerized Web Server Performance Using eBPF-Captured Data*      | T. Takagaki & K. Mizutani                         | 2025 | *IEEJ Transactions on Electrical and Electronic Engineering* | [10.1002/tee.70070](https://doi.org/10.1002/tee.70070?utm_source=chatgpt.com) | Experimental tooling study / letter                | Uses eBPF to correlate system calls with CPU, memory, and disk I/O in a containerized three-tier web application; the reported analysis identifies “writev, epoll_wait, and sched_yield” as significantly affecting web-application performance. Its application stack is not Java.                                             |

**Preprints:** None of these three results was identified as a preprint in the returned metadata; all are journal publications.

## **Evidence gaps**

The Wiley results did not provide a directly relevant study of:

- JFR or NMT instrumentation overhead in virtual-thread server workloads.
- Carrier-thread pinning caused by JNI, Panama FFM, or upcall callbacks.
- CPU pinning, cgroups, or container isolation evaluated specifically for reproducible JMH tests of concurrent JVM servers.
- Fixed Heap/RSS budgets combined with controlled GC and P₉₅/P₉₉ reporting.
- A statistical procedure validated specifically for run-to-run reproducibility of concurrent JVM tail-latency measurements.

The statistical-methodology search returned no matching passages. The three studies above therefore support separate methodological components, not a demonstrated solution to the full review question.

## **Queries sent to Wiley Scholar Gateway**

1\. “Which peer-reviewed studies published from 2023 through 2026 experimentally evaluate methods for reducing measurement noise and improving reproducibility in concurrent Java Virtual Machine (JVM) performance benchmarks? Include JMH microbenchmark methodology, process and environment isolation using Linux control groups, CPU affinity or pinning, containerization, fixed CPU and memory limits, controlled garbage collection, and reporting of tail latency and memory consumption.”

2\. “Which empirical peer-reviewed studies from 2023–2026 investigate low-level observability and performance diagnosis for high-concurrency Java Virtual Machine server applications on Linux, especially Java Flight Recorder (JFR), eBPF, async-profiler, Native Memory Tracking (NMT), resident set size (RSS), virtual-thread scheduling, carrier-thread pinning, JNI or Foreign Function and Memory API calls, and their impact on latency and benchmark validity?”

3\. “What peer-reviewed experimental or methodological research published in 2023–2026 establishes statistical procedures for reproducible performance evaluation of concurrent JVM or managed-runtime systems, including run-to-run variance, warm-up, process isolation, sample sizing, confidence intervals, outlier treatment, hypothesis testing, effect sizes, and tail-latency measurement?”

4\. “Which peer-reviewed studies published from 2023 through 2026 experimentally measure the overhead, accuracy, or usefulness of Java Flight Recorder, eBPF, Linux perf hardware performance counters, async profiling, or Native Memory Tracking when diagnosing concurrent Java server performance, virtual threads, blocking native calls, or tail latency?”

5\. “Which peer-reviewed studies from 2023–2026 use the Java Microbenchmark Harness (JMH) or comparable controlled benchmarking methods and explicitly report JVM warm-up, repeated independent runs, confidence intervals, background-process suppression, CPU or memory isolation, garbage-collection control, or statistical treatment of measurement noise?”

6\. “For the peer-reviewed article ‘A multi-faceted analysis of the performance variability of virtual machines’ by Baresi, Dolci, Quattrocchi, and Rasi (2023), what experimental factors, measurement methodology, sources of performance variation, statistical analyses, and mitigation or isolation techniques are described? Return passages specifically about reproducibility, CPU and memory interference, virtualization effects, repeated measurements, hardware counters, and performance variability.”

A useful next search would concentrate on the missing JVM-specific instrumentation evidence—particularly JFR/NMT overhead and virtual-thread carrier diagnostics—without treating general Linux profiling studies as direct evidence for Loom workloads.