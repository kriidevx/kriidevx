<div align="center">
  <a href="https://kruthikrishna.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./dark_mode.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./light_mode.svg" />
      <img alt="Kruthi Krishna — Systems & Applied AI Overview" src="./light_mode.svg" width="100%" />
    </picture>
  </a>

  <br/><br/>

  <p>
    <a href="https://kruthikrishna.vercel.app"><img src="https://img.shields.io/badge/Portfolio-kruthikrishna.vercel.app-163d9a?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio" /></a>
    <a href="https://hardzy.shop"><img src="https://img.shields.io/badge/Live_Startup-hardzy.shop-0e4a23?style=flat-square&logo=shopify&logoColor=white" alt="Hardzy" /></a>
    <a href="https://kruthikrishna.vercel.app/Kruthi_Krishna_Resume.pdf"><img src="https://img.shields.io/badge/Résumé-1--Page_PDF-9a4906?style=flat-square&logo=readthedocs&logoColor=white" alt="Resume" /></a>
    <a href="https://www.linkedin.com/in/kruthi-krishna/"><img src="https://img.shields.io/badge/LinkedIn-kruthi--krishna-0a66c2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
    <a href="https://x.com/KruthiKrishna17"><img src="https://img.shields.io/badge/X-@KruthiKrishna17-111111?style=flat-square&logo=x&logoColor=white" alt="X" /></a>
    <a href="https://paxel.ycombinator.com/results/zei0zigd"><img src="https://img.shields.io/badge/YC_Paxel-144,577_LOC_Verified-f26522?style=flat-square&logo=ycombinator&logoColor=white" alt="YC Paxel" /></a>
  </p>

  <!-- Animated Dot-Matrix, OLED & Theme-Adaptive Telemetry Cards -->
  <p align="center">
    <a href="https://hardzy.shop">
      <img src="./cards/dotmatrix-telemetry.svg" width="410" alt="Production & National Telemetry" />
    </a>
    <a href="https://kruthikrishna.vercel.app/#selected">
      <img src="./cards/oled-benchmarks.svg" width="410" alt="Retrieval & Edge-AI Benchmarks" />
    </a>
  </p>
  <p align="center">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./cards/languages-dark.svg" />
      <img src="./cards/languages-light.svg" width="410" alt="Commit-Weighted Languages" />
    </picture>
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./cards/systems-dark.svg" />
      <img src="./cards/systems-light.svg" width="410" alt="Flagship Systems" />
    </picture>
  </p>
</div>

---

### Flagship Systems, Patents & Research

| System | Core Mechanism | Proof / Recognition |
| :--- | :--- | :--- |
| **[Hardzy](https://hardzy.shop)** | 2-pass Visual RAG + `pgvector` HNSW $\oplus$ `BM25` RRF ($k=60$) + `Qwen3-8B` $\Delta_{\text{fam}}$ margin + 392-LOC `SECURITY DEFINER` SQL RPC + 7-persona bilingual BOM gate | **144,577 LOC** solo · **2,389 SKUs** · **15 paying accounts (73% reorder)** |
| **[StepSense Pro](https://github.com/kriidevx/stepsense-pro) & [GaitGuard](https://github.com/kriidevx/gaitguard)** | Dual-core ESP32 FreeRTOS piezo-resistive insole (`Core 1` 50 Hz ADC/IMU) + $O(N)$ `FastDTW` + LP Branch-and-Bound (`>95%` state pruning) | **Samsung Solve for Tomorrow #2 Nationwide** (of 39,000+) · **2nd Patent Pending** · **[The Hindu](https://www.thehindu.com/news/national/karnataka/two-bengaluru-students-selected-for-finals-of-indias-young-innovators-samsung-solve-2026/article71571896.ece)** |
| **ENCOREGY Nanogenerator** | Hygroelectric & triboelectric droplet/footstep energy harvesting modeled via Arduino + MATLAB | **Indian Utility Patent Filed** (`App No. 202641084812`) · **100/100 RVCE Best Project** |
| **3D Facial Kinematic Forensics** | 478-pt 3D mesh decoupling 6-DoF pose from jaw/lip velocity $\times F_0$ prosody + `wav2vec 2.0 × DINOv2` Helmholtz energy OOD + `HDBSCAN` | **First-Author Research** (Dept. of ISE, RVCE Bengaluru, 2026) · **20-p ICMR FIW Grant Co-Author** |
| **[FEM-NET](https://github.com/kriidevx/fem-net)** | Flower (`flwr`) + Byzantine-resilient Multi-Krum pairwise $L_2^2$ clinical federated ML + sub-second PubMed RAG | **Google DeepMind Hackathon Top 10** · **WitcHunt Finalist** · **0.83+ ROC AUC** (8K+ records) |
| **[Mnemo](https://github.com/kriidevx/mnemo)** | React Native + `llama.rn` C++ `Qwen2.5-1.5B` Q4_K_M GGUF (`n_gpu_layers: 99`) + `<5 ms` Ebbinghaus SQLite memory DAG | **Top-10 National AI Ranking** · 100% offline, zero cloud |
| **[VoiceGuard-AI](https://github.com/kriidevx/VoiceGuard-AI)** | 3-channel $[M, \Delta M, \Delta^2 M]$ Mel-velocity/acceleration CNN + Android live detector | **Google Vision 2047 Top 10 Nationally** (of 145+ teams) · **94% acc in `<100 ms`** |
| **[BharosaPay](https://github.com/kriidevx/bharosa-pay) & [AlgoVibe](https://github.com/kriidevx/algovibe)** | Coupled `User ↔ Device_ID` bipartite UPI fraud graph (42 vectors); 5-key Round-Robin 429 failover AI judge | **10,000+ builders in 11 days** (Tech4Bharat ₹15L RAG grader) · **[algovibervce.vercel.app](https://algovibervce.vercel.app)** |

<details>
<summary><strong>Expand System Architecture Blueprints (Mermaid)</strong></summary>
<br/>

#### 1. Hardzy — 2-Pass Visual RAG, Inter-Family Margin Reranking & Pessimistic PL/pgSQL Kernel
```mermaid
flowchart LR
  subgraph Ingress["1 · Multimodal Ingress"]
    IMG["Part Photo /<br/>Sarvam saaras:v3 Voice"] --> VLM["2-Pass GPT-4o-mini<br/>Structured Spec Extractor"]
    IMG --> SAFE["0x08-Hardened Hazard<br/>& >₹15K Staff Gate"]
  end
  subgraph RAG["2 · Hybrid RRF + Family-Margin Gate (2,389 SKUs)"]
    VLM --> HNSW["pgvector HNSW (1536-d)"]
    VLM --> BM25["PostgreSQL tsvector BM25"]
    HNSW & BM25 --> RRF["Reciprocal Rank Fusion (k=60)"]
    RRF --> Q8B["Qwen3-Reranker-8B<br/>Δ_fam Margin + Size Grouping"]
  end
  subgraph SQL["3 · 392-LOC SECURITY DEFINER SQL Kernel"]
    Q8B --> ADV["pg_advisory_xact_lock"]
    ADV --> SORT["Sorted UUID FOR UPDATE"]
    SORT --> WA["HMAC Razorpay + 14-Flow WA"]
  end
```

#### 2. 3D Facial Mesh Kinematic Forensics & Energy-Based Open-Set Deepfake Attribution
```mermaid
flowchart LR
  VID["WhatsApp-Compressed<br/>Hindi / Kannada Video"] --> MESH["478-Landmark 3D Mesh<br/>Decouple 6-DoF Pose (R_t, T_t)"]
  VID --> F0["Speech Prosody F0(t)<br/>& wav2vec 2.0 × DINOv2"]
  MESH --> SYNC["Jaw/Lip Velocity ‖ė_jaw‖ × F0"]
  F0 & SYNC --> EN["Helmholtz Free Energy<br/>E(z) = -T log Σ exp(f_k(z)/T)"]
  EN -->|"E(z) ≤ τ"| ATTR["Dual Audio × Visual Attribution"]
  EN -->|"E(z) > τ"| HDB["HDBSCAN Zero-Day Family Discovery"]
```

#### 3. StepSense ESP32 FreeRTOS, GaitGuard LP B&B & FEM-NET Multi-Krum Federated ML
```mermaid
flowchart LR
  C1["ESP32 Core 1:<br/>50 Hz FSR + MPU6050"] -->|"Lock-Free Queue"| C0["ESP32 Core 0:<br/>BLE / Wi-Fi Serializer"]
  C0 --> DTW["Sakoe-Chiba FastDTW<br/>O(N²) → O(N)"]
  DTW --> BNB["LP Branch & Bound<br/>(>95% State Pruning)"]
  HOSP["7 Hospital PyTorch MLPs"] --> KRUM["Multi-Krum L2² Envelope<br/>(0.83+ ROC AUC)"]
```

</details>

---

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kriidevx/kriidevx/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kriidevx/kriidevx/output/github-contribution-grid-snake.svg" />
    <img alt="github contribution grid snake animation" src="https://raw.githubusercontent.com/kriidevx/kriidevx/output/github-contribution-grid-snake.svg" width="100%" />
  </picture>
</div>
