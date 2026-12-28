<!-- HITHESH MEDASANI — INTERACTIVE GITHUB PROFILE -->

<div align="center">

<h1><img src="./assets/brand-mark.svg" width="32" align="absmiddle" alt="HM"/>&nbsp; Hithesh Medasani</h1>

<p><b>AI / ML Engineer</b> &nbsp;·&nbsp; <b>Data Science</b> &nbsp;·&nbsp; <b>Software Engineering</b><br/>
B.Tech Computer Science, <b>VIT University</b> (Class of 2027) &nbsp;·&nbsp; Open to opportunities</p>

<!-- Working in-page anchor navigation -->
<p>
  <a href="#overview"><img src="https://img.shields.io/badge/Overview-1A1714?style=flat-square" alt="Overview"/></a>
  <a href="#key-metrics"><img src="https://img.shields.io/badge/Metrics-FCEAE3?style=flat-square&labelColor=1A1714" alt="Metrics"/></a>
  <a href="#featured-systems"><img src="https://img.shields.io/badge/Systems-E6F1FD?style=flat-square&labelColor=1A1714" alt="Systems"/></a>
  <a href="#build-timeline"><img src="https://img.shields.io/badge/Timeline-FDE68A?style=flat-square&labelColor=1A1714" alt="Timeline"/></a>
  <a href="#how-i-build"><img src="https://img.shields.io/badge/Stack-EFEAFA?style=flat-square&labelColor=1A1714" alt="Stack"/></a>
  <a href="#certifications--activities"><img src="https://img.shields.io/badge/Credentials-DCF2E6?style=flat-square&labelColor=1A1714" alt="Credentials"/></a>
  <a href="#architecture-notes"><img src="https://img.shields.io/badge/Architecture-DE6236?style=flat-square&labelColor=1A1714" alt="Architecture"/></a>
</p>

<!-- Direct action links -->
<p>
  <a href="https://github.com/Hithesh279"><img src="https://img.shields.io/badge/GitHub-Hithesh279-1A1714?style=flat-square&logo=github&logoColor=FFF8EE" alt="GitHub"/></a>
  <a href="https://www.linkedin.com/in/hitheshmedasani"><img src="https://img.shields.io/badge/LinkedIn-hitheshmedasani-2F75C4?style=flat-square&logo=linkedin&logoColor=FFF8EE" alt="LinkedIn"/></a>
  <a href="https://leetcode.com/u/Hithesh2795"><img src="https://img.shields.io/badge/LeetCode-Hithesh2795-D99326?style=flat-square&logo=leetcode&logoColor=1A1714" alt="LeetCode"/></a>
  <a href="mailto:hitheshmedasani27@gmail.com"><img src="https://img.shields.io/badge/Email-hitheshmedasani27%40gmail.com-DE6236?style=flat-square&logo=gmail&logoColor=FFF8EE" alt="Email"/></a>
  <a href="https://neuralsql.hitheshmedasani27.workers.dev"><img src="https://img.shields.io/badge/Live_Demo-NeuralSQL-2E7D5B?style=flat-square&logo=cloudflare&logoColor=FFF8EE" alt="NeuralSQL Live Demo"/></a>
  <a href="https://pixel-craft-wallpaper-studio.vercel.app/"><img src="https://img.shields.io/badge/Live_Demo-PixelCraft-6F52B8?style=flat-square&logo=vercel&logoColor=FFF8EE" alt="PixelCraft Live Demo"/></a>
</p>

</div>

---

## Overview

I build **practical, end-to-end AI systems** designed to run outside notebooks — from browser-side WebAssembly/WebGPU SQL engines and offline quantized LLMs to CPU-optimized computer vision and full-stack software.

> **Interactive tip:** Everything on this page is real selectable text. Click any **section badge** above to jump, expand any **`▸` drawer** below to inspect deep-dives, or pan/zoom/expand the **Mermaid architecture diagrams**.

| Focus | Currently Building | Shipped | Availability |
|:---|:---|:---|:---|
| LLMs · CV · Edge AI · RL · NLP | `NeuralSQL v2.0` &amp; `GuardianDrive AI` | **2** live web apps + Windows `.exe` | Open to AI/ML, DS &amp; SWE roles |

---

## Key Metrics

<!-- METRICS:START -->
| Contributions (1Y) | Activity (Dec 2026) | Public Repositories | Live Shipped |
|:---:|:---:|:---:|:---:|
| **86** | **36** | **14** | **2 + `.exe`** |
| `streak 1d · best 2d` | `commits & pushes` | `13 code · 1 profile` | `Cloudflare · Vercel · Win` |

| Language | Share Bar | Share | Code Volume |
|:---|:---|---:|---:|
| **Python** | `██████████████░░░░` | **80.2%** | `3.37M bytes` |
| **JavaScript** | `█░░░░░░░░░░░░░░░░░` | **8.3%** | `348K bytes` |
| **HTML** | `█░░░░░░░░░░░░░░░░░` | **6.5%** | `275K bytes` |
| **Jupyter Notebook** | `█░░░░░░░░░░░░░░░░░` | **3.0%** | `127K bytes` |
| **CSS** | `█░░░░░░░░░░░░░░░░░` | **1.8%** | `77K bytes` |

*Auto-refreshed daily from GitHub GraphQL · Last updated `2026-12-28`*
<!-- METRICS:END -->

<details>
<summary><b>View editorial metrics card snapshot (SVG)</b></summary>
<br/>
<img alt="Key metrics card snapshot" src="./assets/metrics-grid.svg" width="100%"/>
</details>

---

## Featured Systems

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="https://img.shields.io/badge/Edge_%2B_LLM-FCEAE3?style=flat-square" alt="Edge + LLM"/> &nbsp;<code>500/500 · LIVE</code>
      <h3><a href="https://github.com/Hithesh279/NeuralSQL">NeuralSQL v2.0</a></h3>
      <p><b>Dual-Brain &amp; Edge Text-to-SQL Engine</b></p>
      <p><code>Python</code> <code>PyTorch</code> <code>Ollama</code> <code>Pyodide</code> <code>WebGPU</code> <code>WASM</code></p>
      <details>
        <summary><b>Engineering highlights</b></summary>
        <ul>
          <li>Hybrid custom PyTorch AST model + local offline <code>Qwen-2.5-Coder</code> (Ollama) with consensus execution voting &amp; self-repair.</li>
          <li>Zero-backend Cloudflare Pages mode running Python &amp; SQLite in-browser via WebAssembly/Pyodide + WebGPU.</li>
          <li><b>9 built-in databases</b>, custom SQLite upload, live charts, SQL console &amp; read-only safety checks.</li>
          <li>Automated test suite across <b>500 structured queries (100% accuracy)</b>.</li>
        </ul>
      </details>
      <p>
        <a href="https://neuralsql.hitheshmedasani27.workers.dev"><img src="https://img.shields.io/badge/Live-2E7D5B?style=flat-square&logo=cloudflare&logoColor=white" alt="Live Demo"/></a>
        <a href="https://github.com/Hithesh279/NeuralSQL"><img src="https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=white" alt="Source"/></a>
        <a href="#architecture-notes"><img src="https://img.shields.io/badge/Diagram-DE6236?style=flat-square" alt="Diagram"/></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="https://img.shields.io/badge/Computer_Vision-E6F1FD?style=flat-square" alt="Computer Vision"/> &nbsp;<code>30 FPS CPU</code>
      <h3><a href="https://github.com/Hithesh279/AI-Driver-Monitoring-System">GuardianDrive AI</a></h3>
      <p><b>Real-Time CPU Driver Safety Co-Pilot</b></p>
      <p><code>Python</code> <code>OpenCV</code> <code>MediaPipe</code> <code>YOLOv8</code> <code>FastAPI</code> <code>WebSockets</code></p>
      <details>
        <summary><b>Engineering highlights</b></summary>
        <ul>
          <li>CPU-only CV pipeline (<b>30 FPS target</b>) tracking eye closure (EAR/PERCLOS), yawning, 3D head pose &amp; gaze with blink suppression.</li>
          <li>YOLOv8 phone/bottle detection with face-based proximity filtering to ignore passenger devices.</li>
          <li>Weighted safety rules + Scikit-Learn Random Forest hybrid risk engine (Low / Medium / High).</li>
          <li>FastAPI + WebSockets MJPEG dashboard, offline voice warnings, SQLite trip logs &amp; Google Maps emergency alerts.</li>
        </ul>
      </details>
      <p>
        <a href="https://github.com/Hithesh279/AI-Driver-Monitoring-System"><img src="https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=white" alt="Source"/></a>
        <a href="#architecture-notes"><img src="https://img.shields.io/badge/Diagram-DE6236?style=flat-square" alt="Diagram"/></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://img.shields.io/badge/Data_%26_BI-FDE68A?style=flat-square" alt="Data and BI"/> &nbsp;<code>97/97 TESTS</code>
      <h3><a href="https://github.com/Hithesh279/E-commerce-Customer-Intelligence-Personalization-Platform">E-Commerce Customer Intel</a></h3>
      <p><b>NLP, 11-Aspect ABSA &amp; Personalization Platform</b></p>
      <p><code>Python</code> <code>NLP</code> <code>FastAPI</code> <code>Streamlit</code> <code>SQLite</code> <code>Power BI</code></p>
      <details>
        <summary><b>Engineering highlights</b></summary>
        <ul>
          <li>11-aspect sentiment analysis with negation-window polarity inversion &amp; NMF topic modeling.</li>
          <li>4-strategy hybrid recommender (Popularity, Content-Based, Collaborative, Hybrid) with time-aware evaluation.</li>
          <li>Star-Schema BI analytics, 12 auto-dashboard templates &amp; executive report exports.</li>
          <li>Verified end-to-end with <b>97 / 97 passing pytest tests</b>.</li>
        </ul>
      </details>
      <p>
        <a href="https://github.com/Hithesh279/E-commerce-Customer-Intelligence-Personalization-Platform"><img src="https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=white" alt="Source"/></a>
        <a href="#architecture-notes"><img src="https://img.shields.io/badge/Diagram-DE6236?style=flat-square" alt="Diagram"/></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="https://img.shields.io/badge/Reinforcement_Learning-EFEAFA?style=flat-square" alt="Reinforcement Learning"/> &nbsp;<code>SELF-PLAY</code>
      <h3><a href="https://github.com/Hithesh279/CheckMate-RL">CheckMate-RL</a></h3>
      <p><b>Dual-Agent Self-Play Chess Arena</b></p>
      <p><code>Python</code> <code>PyTorch</code> <code>DQN</code> <code>PPO-LSTM</code> <code>python-chess</code></p>
      <details>
        <summary><b>Engineering highlights</b></summary>
        <ul>
          <li>White: <b>Double Dueling DQN + Prioritised Experience Replay</b> (value-based).</li>
          <li>Black: <b>PPO with LSTM memory + Entropy Annealing</b> (policy-based).</li>
          <li>Rich reward shaping, head-to-head tournaments, optional Stockfish benchmarking &amp; replay viewer GUI.</li>
        </ul>
      </details>
      <p>
        <a href="https://github.com/Hithesh279/CheckMate-RL"><img src="https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=white" alt="Source"/></a>
        <a href="#architecture-notes"><img src="https://img.shields.io/badge/Diagram-DE6236?style=flat-square" alt="Diagram"/></a>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://img.shields.io/badge/Agentic_App-DCF2E6?style=flat-square" alt="Agentic App"/> &nbsp;<code>LOCAL PRIVATE</code>
      <h3><a href="https://github.com/Hithesh279/SmartResume-Screener">ResumeIQ (SmartResume)</a></h3>
      <p><b>Multi-Provider LLM Candidate Evaluator</b></p>
      <p><code>FastAPI</code> <code>React 18</code> <code>JavaScript</code> <code>LLMs</code> <code>SQLite</code></p>
      <details>
        <summary><b>Engineering highlights</b></summary>
        <ul>
          <li>Batch screens 1–50 PDF resumes with in-memory parsing (no resume copies saved to disk).</li>
          <li>Two-stage LLM pipeline: structured JSON extraction + objective 1–100 semantic fit scoring.</li>
          <li>Switch live between <b>Gemini, Claude, OpenAI &amp; Grok</b> with skill-gap breakdowns and local SQLite privacy.</li>
        </ul>
      </details>
      <p>
        <a href="https://github.com/Hithesh279/SmartResume-Screener"><img src="https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=white" alt="Source"/></a>
      </p>
    </td>
    <td width="50%" valign="top">
      <img src="https://img.shields.io/badge/Creative_Tool-F3EDE4?style=flat-square" alt="Creative Tool"/> &nbsp;<code>WEB + .EXE</code>
      <h3><a href="https://github.com/Hithesh279/PixelCraft-Wallpaper-Studio">PixelCraft Studio</a></h3>
      <p><b>Procedural 4K Wallpapers &amp; Desktop App</b></p>
      <p><code>Python</code> <code>JavaScript</code> <code>HTML5 Canvas</code> <code>Vercel</code> <code>.exe</code></p>
      <details>
        <summary><b>Engineering highlights</b></summary>
        <ul>
          <li><b>12 real-time procedural Canvas algorithms</b> paired with Wallhaven 4K search (1M+ wallpapers).</li>
          <li>Dominant hex-palette color filtering, uncompressed 4K desktop/mobile exports &amp; 1-click wallpaper apply.</li>
          <li>Shipped both as a live Vercel web app and standalone Windows <code>.exe</code> release.</li>
        </ul>
      </details>
      <p>
        <a href="https://pixel-craft-wallpaper-studio.vercel.app/"><img src="https://img.shields.io/badge/Live-6F52B8?style=flat-square&logo=vercel&logoColor=white" alt="Live Demo"/></a>
        <a href="https://github.com/Hithesh279/PixelCraft-Wallpaper-Studio/releases"><img src="https://img.shields.io/badge/.exe-2E7D5B?style=flat-square&logo=windows&logoColor=white" alt="Windows .exe"/></a>
        <a href="https://github.com/Hithesh279/PixelCraft-Wallpaper-Studio"><img src="https://img.shields.io/badge/Source-1A1714?style=flat-square&logo=github&logoColor=white" alt="Source"/></a>
      </p>
    </td>
  </tr>
</table>

<details>
<summary><b>Explore all 7 additional repositories</b></summary>
<br/>

| Repository | Stack | Summary |
|:---|:---|:---|
| [SmartTone-VoiceTranslator](https://github.com/Hithesh279/SmartTone-VoiceTranslator) | `JavaScript` `CSS` `HTML` | 5-dialect voice translator (EN, HI, TA, TE, KN) with Web Speech API &amp; Gemini tone mode |
| [Oxygen-Browser](https://github.com/Hithesh279/Oxygen-Browser) | `Java` `JavaFX` `Maven` | Lightweight standalone desktop web browser powered by JavaFX WebView |
| [NexRate--Currency-Converter](https://github.com/Hithesh279/NexRate--Currency-Converter) | `JavaScript` `CSS` `HTML` | Real-time 170+ currency converter with 5 customizable dark themes |
| [customer-churn-prediction](https://github.com/Hithesh279/customer-churn-prediction) | `Python` `scikit-learn` | Supervised ML pipeline predicting customer churn |
| [Mental-Health-Prediction](https://github.com/Hithesh279/Mental-Health-Prediction) | `Jupyter` `Python` `TF-IDF` | Survey + NLP risk level classifier (`Low` / `Medium` / `High`) |
| [product-analytics-ab-testing](https://github.com/Hithesh279/product-analytics-ab-testing) | `Jupyter` `SciPy` `Power BI` | Onboarding rollout A/B experiment with hypothesis testing &amp; confidence intervals |
| [Sentiment-analyser](https://github.com/Hithesh279/Sentiment-analyser) | `Jupyter` `Python` | Early NLP sentiment analysis notebook |

</details>

---

## Build Timeline

| Phase | Period | Share of Repos | Focus |
|:---|:---|:---:|:---|
| **1 · ML Foundations** | Jul 2025 – Jan 2026 | `4 repos (29%)` | Classical ML, NLP notebooks, statistical A/B testing |
| **2 · RL &amp; Full-Stack** | May – Jul 2026 | `4 repos (29%)` | Deep RL self-play, Java desktop, web apps &amp; voice AI |
| **3 · Shipped AI Systems** | Aug – Dec 2026 | `5 repos (36%)` | Edge LLMs, real-time CV, tested BI suites &amp; `.exe` releases |

<details>
<summary><b>Phase 1 — ML Foundations (Jul 2025 – Jan 2026)</b></summary>
<br/>

- [Sentiment-analyser](https://github.com/Hithesh279/Sentiment-analyser) — Jul 2025
- [product-analytics-ab-testing](https://github.com/Hithesh279/product-analytics-ab-testing) — Jan 2026
- [Mental-Health-Prediction](https://github.com/Hithesh279/Mental-Health-Prediction) — Jan 2026
- [customer-churn-prediction](https://github.com/Hithesh279/customer-churn-prediction) — Jan 2026

</details>

<details>
<summary><b>Phase 2 — RL &amp; Full-Stack (May – Jul 2026)</b></summary>
<br/>

- [NexRate--Currency-Converter](https://github.com/Hithesh279/NexRate--Currency-Converter) — May 2026
- [SmartTone-VoiceTranslator](https://github.com/Hithesh279/SmartTone-VoiceTranslator) — May 2026
- [Oxygen-Browser](https://github.com/Hithesh279/Oxygen-Browser) — Jun 2026
- [CheckMate-RL](https://github.com/Hithesh279/CheckMate-RL) — May–Jul 2026

</details>

<details open>
<summary><b>Phase 3 — Shift to Deployed AI Systems (Aug – Dec 2026)</b></summary>
<br/>

- [SmartResume-Screener (ResumeIQ)](https://github.com/Hithesh279/SmartResume-Screener) — Aug–Oct 2026
- [PixelCraft-Wallpaper-Studio](https://github.com/Hithesh279/PixelCraft-Wallpaper-Studio) — Sep 2026 *(Web + Windows `.exe`)*
- [E-commerce-Customer-Intelligence-Personalization-Platform](https://github.com/Hithesh279/E-commerce-Customer-Intelligence-Personalization-Platform) — Sep–Nov 2026 *(97/97 tests)*
- [AI-Driver-Monitoring-System (GuardianDrive AI)](https://github.com/Hithesh279/AI-Driver-Monitoring-System) — Oct–Dec 2026 *(30 FPS CPU)*
- [NeuralSQL v2.0](https://github.com/Hithesh279/NeuralSQL) — Dec 2026 *(Live Edge + 500/500 SQL)*

</details>

---

## How I Build

<details open>
<summary><b>1 · Languages &amp; CS Fundamentals</b> — <code>Python · 80.2%</code></summary>
<br/>

- **Languages:** `Python`, `Java`, `SQL`, `JavaScript`, `HTML`, `CSS`
- **Core CS:** `Data Structures & Algorithms` ([LeetCode @Hithesh2795](https://leetcode.com/u/Hithesh2795)), `OOPS`, `DBMS`, `Operating Systems`, `Computer Networks`, `SDLC`

</details>

<details>
<summary><b>2 · AI, ML &amp; Computer Vision</b> — <code>PyTorch · YOLOv8</code></summary>
<br/>

- **Frameworks:** `PyTorch`, `TensorFlow`, `Scikit-Learn`, `OpenCV`, `MediaPipe (478-pt Face Mesh)`, `python-chess`
- **Domains:** `CNNs`, `Reinforcement Learning (DDQN / PPO-LSTM)`, `Explainable Tabular ML`, `Real-Time CPU Vision`

</details>

<details>
<summary><b>3 · LLMs, NLP &amp; Edge Inference</b> — <code>Local-First</code></summary>
<br/>

- **Models &amp; APIs:** `Ollama (Qwen-2.5-Coder)`, `Google Gemini`, `Anthropic Claude`, `OpenAI`, `xAI Grok`
- **Edge &amp; Safety:** `Pyodide`, `WebLLM`, `WebGPU`, `sql.js`, `sqlglot`, `Prompt Design`, `RAG Basics`, `ABSA &amp; NMF`

</details>

<details>
<summary><b>4 · Backend, Cloud &amp; Shipping</b> — <code>Production</code></summary>
<br/>

- **App Layer:** `FastAPI`, `WebSockets`, `React 18`, `Streamlit`, `Docker`, `Power BI`, `Excel`
- **Data &amp; Hosting:** `SQLite`, `MySQL`, `MongoDB`, `Firebase`, `AWS`, `Cloudflare Pages`, `Vercel`, `Git`, `GitHub`, `Google Colab`

</details>

---

## Certifications & Activities

| Credential | Issuer | Category |
|:---|:---|:---|
| **AWS Cloud Foundations** | Amazon Web Services *(Credly Badge)* | Cloud |
| **GenAI using Watsonx** | IBM | Generative AI |
| **Machine Learning** | IBM | ML |
| **MATLAB Onramp** | MathWorks | Scientific Computing |
| **IGNITE 3.4** | Wadhwani Foundation | Entrepreneurship |

- **ECS Expo presenter** — live AI/ML and analytical project demonstrations to technical and non-technical audiences.
- **AWS foundational badge** — verified via Credly.
- **Active DSA practice** — solving algorithmic problems in Python on [LeetCode (@Hithesh2795)](https://leetcode.com/u/Hithesh2795).

---

## Architecture Notes

*Native GitHub Mermaid diagrams — click any drawer below and use GitHub's built-in **zoom, pan, expand &amp; copy** controls.*

<details open>
<summary><b>1 · NeuralSQL v2.0 — Dual-Brain &amp; Edge Inference Pipeline</b></summary>
<br/>

```mermaid
flowchart LR
  Q["Natural Language Query"] --> R["Router & Schema Binder"]
  R --> B1["Brain 1: PyTorch AST + Grammar Mask"]
  B1 --> G{"Complexity / Audit Gate"}
  G -->|"Simple / Verified"| S["SQLite Sandbox Audit"]
  G -->|"Complex / Escalate"| B2["Brain 2: Qwen-2.5-Coder (Ollama) / WebLLM"]
  B2 --> V["Consensus Voting & Self-Repair"]
  V --> S
  S --> O["Safe Query Result"]
```

</details>

<details>
<summary><b>2 · GuardianDrive AI — Real-Time 30 FPS CPU Safety Pipeline</b></summary>
<br/>

```mermaid
flowchart LR
  Cam["Live Webcam (30 FPS CPU)"] --> MP["MediaPipe 478-pt Face & Iris"]
  Cam --> YOLO["YOLOv8 Object Detection"]
  MP --> F["Blink Suppression & EAR / PERCLOS"]
  YOLO --> PF["Driver Proximity Filter"]
  F --> RF["Hybrid Random Forest Risk Engine"]
  PF --> RF
  RF --> V["Offline Voice Warnings & WebSockets MJPEG"]
  RF --> SOS["SQLite Trip Log & Maps Emergency Alert"]
```

</details>

<details>
<summary><b>3 · CheckMate-RL — Dual-Agent Self-Play Training Loop</b></summary>
<br/>

```mermaid
flowchart LR
  Env["python-chess Environment"] --> W["White: Double Dueling DQN + PER"]
  Env --> B["Black: PPO-LSTM + Entropy Annealing"]
  W --> RS["Reward Shaping (Material / Position / Safety)"]
  B --> RS
  RS --> Eval["Head-to-Head Tournaments & Stockfish Benchmark"]
  Eval --> Env
```

</details>

<details>
<summary><b>4 · E-Commerce Customer Intelligence — Data-to-Decision Flow</b></summary>
<br/>

```mermaid
flowchart LR
  Ingest["Universal Ingestion & Auto-Templates"] --> NLP["11-Aspect ABSA + NMF Topics"]
  Ingest --> Rec["4-Strategy Hybrid Recommender"]
  NLP --> DW["SQLite Star Schema"]
  Rec --> DW
  DW --> UI["Streamlit + FastAPI REST + Power BI"]
```

</details>

---

<div align="center">

<p><b>Always building · Always exploring · Always learning</b></p>
<p>
  <a href="#top"><img src="https://img.shields.io/badge/%E2%86%91_Back_to_top-1A1714?style=flat-square" alt="Back to top"/></a>
  <a href="mailto:hitheshmedasani27@gmail.com"><img src="https://img.shields.io/badge/Say_hello-hitheshmedasani27%40gmail.com-DE6236?style=flat-square" alt="Email Hithesh"/></a>
</p>

</div>
