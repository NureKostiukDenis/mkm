---
Date: 2026-12-09
tags:
  - AI
Service: ChatGPT
Model: Auto
Relevance:
Additional:
  - mb
  - "mcp: Consensus"
Related:
---

# PROMPT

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

# RESULT

## **Consensus literature search results (2023–2026)**

**Search outcome:** The searches identified several relevant peer-reviewed studies, but no study in the returned results directly establishes the complete causal chain:

JNI/FFM/upcall execution → carrier-thread pinning → carrier-pool exhaustion → P95/P99 degradation of concurrent socket/file I/O.

The strongest evidence is therefore adjacent rather than conclusive. I have distinguished direct JVM evidence from related native-interoperability and M:N-runtime research.

### **1. Retrieved studies**

| Title                                                                                                                                                                                                                                                                                          | Authors                                                                                                               | Year | Venue                                   | DOI / arXiv ID | Study type                                    | One-sentence relevance                                                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------- | ---- | --------------------------------------- | -------------- | --------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Considerations for integrating virtual threads in a Java framework: a Quarkus example in a resource-constrained environment](https://consensus.app/papers/navarro-ponge-considerations-for-integrating-virtual-threads-in/w:b058fba2-b7ba-4ada-85d0-be3f7107e159/?utm_source=chatgpt.com) [1] | Arthur Navarro, Julien Ponge, Frédéric Le Mouël, Clément Escoffier                                                    | 2023 | ACM DEBS                                | Not returned   | Empirical benchmarking                        | "Our study reveals that the integration of virtual threads in Quarkus doesn't perform as well as Quarkus-reactive."                                                     |
| [Analysis Of Virtual Threads In Spring Applications](https://consensus.app/papers/likus-kru%C5%BCel-analysis-of-virtual-threads-in-spring-applications/w:e31e0186-d23c-408b-8b91-2c759e332134/?utm_source=chatgpt.com) [2]                                                                     | Patryk Likus, Filip Krużel                                                                                            | 2025 | ECMS                                    | Not returned   | Experimental performance evaluation           | "The tests focus on performance regarding the request processing time" in concurrent REST API workloads.                                                                |
| [MetaFFI—Multilingual Indirect Interoperability System](https://consensus.app/papers/chernyshahar-yehudai-metaffimultilingual-indirect-interoperability/w:8bfdce39-a549-47b6-b99c-ac9c882b8c69/?utm_source=chatgpt.com) [3]                                                                    | Tsvi Cherny-Shahar, Amiram Yehudai                                                                                    | 2025 | Software, 4                             | Not returned   | System design and experimental evaluation     | "including objects and complex types, and even cross-language callbacks" makes this relevant to FFI and upcall interoperability.                                        |
| [Unified Shared Memory: Friend or Foe? Understanding the Implications of Unified Memory on Managed Heaps](https://consensus.app/papers/fumero-blanaru-unified-shared-memory-friend-or-foe-understanding/w:8430fa60-c532-43d2-a642-52898bd620fb/?utm_source=chatgpt.com) [4]                    | Juan José Fumero, Florin Blanaru, Athanasios Stratikopoulos, Steve Dohrmann, Sandhya Viswanathan, Christos Kotselidis | 2023 | ACM SIGPLAN MPLR                        | Not returned   | Experimental runtime evaluation               | "need to block the GC when running native code (e.g, JNI code)" provides evidence of native-code interactions with managed-runtime resource management.                 |
| [Culexus: Goroutine-Granular Detection and Mitigation of Algorithmic Complexity Attacks in Go Microservices](https://consensus.app/papers/peng-wu-culexus-goroutinegranular-detection-and-mitigation/w:e7fbfded-087d-4eed-9ce3-ac04a06010bf/?utm_source=chatgpt.com) [5]                       | Yihao Peng, Yiming Wu, Biao Ma, Risheng Wei, Hao Xi, Yue Chen, Hai Wan, Xibin Zhao                                    | 2026 | IEEE Transactions on Services Computing | Not returned   | Runtime design and experimental evaluation    | "trapped in CGo calls" identifies native-call execution as a relevant problem in an M:N goroutine runtime.                                                              |
| [REEF: Energy-Efficient, Application-QoS-Aware Thread Processing in Oversubscribed Server Environments](https://consensus.app/papers/li-jiang-reef-energyefficient-applicationqosaware-thread/w:9aa51931-8f3e-408d-8866-7bac69d9530e/?utm_source=chatgpt.com) [6]                              | Ning Li, Hong Min Jiang, Hao Che, Z. Wang                                                                             | 2025 | ACM SoCC                                | Not returned   | Systems research and experimental evaluation  | "thread oversubscription" introduces resource contention, and the study evaluates P99 tail-latency implications in storage-intensive servers.                           |
| [PoolRunner: An Extensible Performance Testing Simulation Tool for Thread-Pool Middleware](https://consensus.app/papers/bahadur-ahmad-poolrunner-an-extensible-performance-testing/w:ff89aec9-3001-4625-ae9a-34ab3af5ce48/?utm_source=chatgpt.com) [7]                                         | Faisal Bahadur, Zulfiqar Ahmad, Abdulmohsen Algarni                                                                   | 2025 | IEEE Access, 13                         | Not returned   | Benchmarking tool and experimental validation | "an extendible framework within the tool that enables researchers to embed and compare their custom TPS implementations" supports thread-pool benchmarking methodology. |

### **2. Relevant preprint — not peer-reviewed evidence**

| Title                                                                                                                                                                                                                                            | Authors                                       | Year | Venue / identifier              | Study type                          | One-sentence relevance                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------- | ---- | ------------------------------- | ----------------------------------- | ------------------------------------------------------------------------------------------------------- |
| [Reducing Tail Latencies Through Environment- and Neighbour-aware Thread Management](https://consensus.app/papers/jeffery-jensen-reducing-tail-latencies-through-environment-and/w:1efc98ca-d98a-4584-bf73-d24744eec596/?utm_source=chatgpt.com) | Andrew Jeffery, Chris Jensen, Richard Mortier | 2024 | arXiv:2407.11582 — **Preprint** | Experimental thread-pool evaluation | "CPU overcommitment by OS threads leads to high tail latencies when applications are under heavy load." |

### **3. Evidence assessment**

| Research dimension                             | Evidence found                      | Assessment                                              |
| ---------------------------------------------- | ----------------------------------- | ------------------------------------------------------- |
| Virtual-thread scalability                     | [1], [2]                            | Available                                               |
| Native interoperability / FFI                  | [3], [4]                            | Available, but not specifically Loom carrier exhaustion |
| Native calls in M:N runtimes                   | [5]                                 | Relevant adjacent evidence                              |
| Thread-pool oversubscription                   | [6], [7]                            | Available                                               |
| P99 tail-latency degradation                   | [6] and preprint                    | Available in adjacent workloads                         |
| JNI/FFM-induced carrier pinning                | No directly matching study returned | Not established                                         |
| Upcall-induced carrier exhaustion              | No directly matching study returned | Not established                                         |
| Mixed socket/file I/O under carrier starvation | No directly matching study returned | Not established                                         |
| Fixed Heap/RSS/NMT budgets and controlled GC   | No directly matching study returned | Not established                                         |

### **4. Research gap**

The most important gap is the lack of a directly matching experimental study combining:

1. JDK 21–25 virtual threads.
2. JNI versus Panama FFM downcalls and upcalls.
3. Carrier-thread pinning and scheduler compensation.
4. Concurrent socket and file I/O.
5. Carrier-pool saturation and isolation strategies.
6. P50/P95/P99 measurements under identical load.
7. Fixed heap and RSS/NMT budgets with controlled GC.

The retrieved literature supports investigating these mechanisms independently, but does not demonstrate their combined effects under your specified experimental conditions.

### **5. Queries sent to Consensus**

Three distinct searches were executed:

1. **Narrow JVM/Loom query:** `Java virtual threads Project Loom carrier thread pinning JNI native calls scalability latency`
2. **FFM/interoperability query:** `Java Foreign Function and Memory API FFM JNI upcalls virtual threads native interoperability performance`
3. **Broader M:N/runtime query:** `M:N threading runtimes thread pool exhaustion blocking native calls tail latency P95 P99 concurrent I/O`

All searches included the 2023–2026 year restriction and computer-science domain.

**Bibliographic limitation:** Consensus did not return DOI identifiers for the fetched records. I have not invented DOI values or treated arXiv preprints as peer-reviewed publications.

**Conclusion:** The search found relevant supporting literature, but the central research question remains insufficiently covered by the retrieved studies. In particular, the interaction between native calls, carrier pinning, and P99 latency under controlled JVM memory constraints remains an identifiable research opportunity.

A useful next step would be a targeted citation-graph search around the Quarkus virtual-thread benchmark and the Culexus M:N runtime study.