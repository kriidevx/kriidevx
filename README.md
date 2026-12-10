<div align="center">
  <a href="https://kruthikrishna-repo.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./dark_mode.svg?v=7" />
      <source media="(prefers-color-scheme: light)" srcset="./light_mode.svg?v=7" />
      <img alt="Kruthi Krishna — Systems & Applied AI Engineer" src="./light_mode.svg?v=7" width="100%" />
    </picture>
  </a>

  <p>
    <a href="https://kruthikrishna-repo.vercel.app"><img src="https://img.shields.io/badge/Portfolio-live-163d9a?style=flat-square&logo=vercel&logoColor=white" alt="Portfolio" /></a>
    <a href="https://kruthikrishna-repo.vercel.app/Kruthi_Krishna_Resume.pdf"><img src="https://img.shields.io/badge/Résumé-1--page_PDF-9a4906?style=flat-square" alt="Resume" /></a>
    <a href="https://www.linkedin.com/in/kruthi-krishna/"><img src="https://img.shields.io/badge/LinkedIn-kruthi--krishna-0a66c2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
    <a href="https://x.com/KruthiKrishna17"><img src="https://img.shields.io/badge/X-@KruthiKrishna17-111111?style=flat-square&logo=x&logoColor=white" alt="X" /></a>
    <a href="https://paxel.ycombinator.com/results/zei0zigd"><img src="https://img.shields.io/badge/YC_Paxel-verified-f26522?style=flat-square&logo=ycombinator&logoColor=white" alt="YC Paxel" /></a>
  </p>

  <p>
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./cards/proof-light.svg?v=7" />
      <img src="./cards/dotmatrix-telemetry.svg?v=7" width="400" alt="National proof" />
    </picture>
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./cards/bench-light.svg?v=7" />
      <img src="./cards/oled-benchmarks.svg?v=7" width="400" alt="Benchmarks" />
    </picture>
  </p>
  <p>
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./cards/languages-dark.svg?v=7" />
      <img src="./cards/languages-light.svg?v=7" width="400" alt="Languages" />
    </picture>
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./cards/systems-dark.svg?v=7" />
      <img src="./cards/systems-light.svg?v=7" width="400" alt="Flagship systems" />
    </picture>
  </p>
</div>

---

### What I ship

Mechanisms over demos — retrieval margins, race-safe SQL, on-device GGUF, dual-core FreeRTOS, Byzantine FL, and compression-surviving forensics.

| Repo | Mechanism | Proof |
| :--- | :--- | :--- |
| **[stepsense-pro](https://github.com/kriidevx/stepsense-pro)** · **[gaitguard](https://github.com/kriidevx/gaitguard)** | Dual-core ESP32 FreeRTOS plantar telemetry + Sakoe-Chiba FastDTW $O(N)$ + LP Branch-and-Bound (`>95%` pruned) | **Samsung Solve #2** / 39,000+ · 2nd patent pending · [The Hindu](https://www.thehindu.com/news/national/karnataka/two-bengaluru-students-selected-for-finals-of-indias-young-innovators-samsung-solve-2026/article71571896.ece) |
| **[mnemo](https://github.com/kriidevx/mnemo)** | `llama.rn` Qwen2.5-1.5B Q4_K_M GGUF (`n_gpu_layers: 99`) + Ebbinghaus SQLite memory DAG `<5 ms` | Top-10 National AI · 100% offline |
| **[fem-net](https://github.com/kriidevx/fem-net)** | Flower Multi-Krum $L_2^2$ Byzantine FL across 7 clinical MLPs + FAISS PubMed RAG | **DeepMind Top 10** · 0.83+ ROC AUC |
| **[VoiceGuard-AI](https://github.com/kriidevx/VoiceGuard-AI)** | 3-channel $[M,\Delta M,\Delta^2 M]$ Mel CNN · live Opus/WebM detector | **Vision 2047 Top 10** · 94% `<100 ms` |
| **[bharosa-pay](https://github.com/kriidevx/bharosa-pay)** | `User ↔ Device_ID` bipartite UPI mule-ring graph · 42-vector risk firewall | sub-100 ms pre-PIN |
| **[algovibe](https://github.com/kriidevx/algovibe)** | 5-key Round-Robin temp-0 JSON-schema LLM judge + Supabase RLS | **10,000+ builders / 11 days** · [live](https://algovibervce.vercel.app) |
| **[AccessAI](https://github.com/kriidevx/AccessAI)** · **[final-main-el](https://github.com/kriidevx/final-main-el)** | 60 mm StereoSGBM + 300-iter RANSAC/SVD floor plane · Kalman ultrasonic fusion · YOLOv8 | edge assistive CV |
| **[vector-search](https://github.com/kriidevx/vector-search)** | Docker/Nginx multimodal embedding queues · async image index workers | decoupled upload latency |
| **ENCOREGY** | Hygroelectric / triboelectric nanogenerator (Arduino + MATLAB) | **Indian Utility Patent** `202641084812` · 100/100 RVCE |
| **3D Facial Forensics** | 478-pt mesh · jaw/lip velocity × $F_0$ · `wav2vec 2.0 × DINOv2` energy OOD + HDBSCAN | First-author · ICMR FIW co-author |

<details>
<summary><strong>Architecture blueprints</strong></summary>
<br/>

```mermaid
flowchart LR
  VID["WhatsApp-compressed<br/>Hindi / Kannada video"] --> MESH["478-pt 3D mesh<br/>decouple 6-DoF pose"]
  VID --> F0["F0 prosody · wav2vec × DINOv2"]
  MESH --> SYNC["jaw/lip velocity × F0"]
  F0 & SYNC --> EN["Helmholtz energy OOD"]
  EN -->|"E ≤ τ"| ATTR["audio × visual attribution"]
  EN -->|"E > τ"| HDB["HDBSCAN zero-day families"]
```

```mermaid
flowchart LR
  C1["ESP32 Core 1 · 50 Hz FSR+IMU"] -->|"lock-free queue"| C0["Core 0 · BLE/Wi-Fi"]
  C0 --> DTW["FastDTW O(N)"]
  DTW --> BNB["LP B&amp;B · >95% prune"]
  HOSP["7 hospital MLPs"] --> KRUM["Multi-Krum L₂²"]
```

```mermaid
flowchart LR
  L["Listener"] --> R["Reasoner · Ebbinghaus R(Δt)"]
  R --> G["Generator · 99-layer GGUF"]
```

</details>

---

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/kriidevx/kriidevx/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/kriidevx/kriidevx/output/github-contribution-grid-snake.svg" />
    <img alt="github contribution snake" src="https://raw.githubusercontent.com/kriidevx/kriidevx/output/github-contribution-grid-snake.svg" width="100%" />
  </picture>
</div>
