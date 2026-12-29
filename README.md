<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=00ff41&height=200&section=header&text=Vitor%20Silva&fontSize=50&fontColor=ffffff&desc=AI%20Software%20Engineer&descAlignY=70&descAlign=50" alt="Vitor Silva - AI Software Engineer" />
</p>

<p align="center">
  <a href="https://vitorsilva.page"><img src="https://img.shields.io/badge/Portfolio-vitorsilva.page-00ff41?style=for-the-badge&logo=vercel&logoColor=white" /></a>
  <a href="https://linkedin.com/in/vitorsilva-aieng"><img src="https://img.shields.io/badge/LinkedIn-vitorsilva--aieng-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="https://github.com/vdfs89"><img src="https://img.shields.io/badge/GitHub-vdfs89-181717?style=for-the-badge&logo=github&logoColor=white" /></a>
  <a href="mailto:mkmillhouse89@gmail.com"><img src="https://img.shields.io/badge/Email-Hire%20Me-EA4335?style=for-the-badge&logo=gmail&logoColor=white" /></a>
</p>

<p align="center">
  <b>Junior Full Stack &amp; AI Developer • Python • FastAPI • Next.js • LLM apps with RAG</b>
</p>

---

## Hi, I'm Vitor Silva 👋

### Junior Full Stack & AI Developer | Python • FastAPI • Next.js • LLM applications

> I build applications with LLMs, and I care about what happens when a provider fails or an answer is wrong.

My projects deal with the unglamorous parts: **retries and provider fallback, audit logs, data isolation and tests.**

I bring **14 years of operations experience** into software development, and I am moving into a junior full stack / AI developer role.

📍 Curitiba, Brazil · **Open to international remote**

---

## 🚀 Anchor Projects

### 💰 [MestreGrana — Personal Finance AI Assistant](https://github.com/vdfs89/InvestimentoDIO) · [live demo](https://mestregrana.streamlit.app/)
**Problem:** Personal finance is spread across spreadsheets and apps, with little guidance and no single view of where the money goes.
**Solution:** A Streamlit app with a chat assistant (with voice), a dashboard, income-statement and cash-flow reports and a simulator for 15+ financial products.
**Impact:** LLM client that retries and falls back across Groq, Gemini and OpenAI • Neon Postgres and MongoDB repositories with a CSV/JSON fallback • audit log and LGPD-oriented data security • 50+ tests, 3 CI workflows, Docker
**Stack:** `Streamlit` `Python` `Groq` `Gemini` `OpenAI` `PostgreSQL` `MongoDB` `Docker`

### 🎓 [FluencyForge — AI English Tutor](https://fluencyforge.streamlit.app/) *(private repository)*
**Problem:** Learners need conversation practice and immediate feedback outside a classroom.
**Solution:** Chat practice with instant grammar correction, speech (Whisper transcription, voice synthesis, pronunciation practice) and gamification, behind a FastAPI backend.
**Impact:** LangChain chain over Groq with fallback to other providers • Supabase persistence • 400+ tests and 13 CI workflows
**Stack:** `Streamlit` `FastAPI` `LangChain` `Groq` `Whisper` `Supabase`

### 🧬 [Aether Oncology — Clinical AI Platform](https://github.com/vdfs89/Aether_Oncology)
**Problem:** Clinical AI needs traceability: which model produced a prediction, from which data, with a verifiable audit trail.
**Solution:** FastAPI backend with PyTorch and scikit-learn models tracked in MLflow, MongoDB storage and a Next.js 15 + TypeScript frontend.
**Impact:** Hash-chained audit trail • data lineage and generated model cards • 240+ tests. Its own model card reports that the legacy model has no learnable signal (ROC-AUC 0.50), so it is a platform exercise, not a clinical result.
**Stack:** `Python` `FastAPI` `PyTorch` `MLflow` `MongoDB` `Next.js` `TypeScript`

### 🍷 [Harmoniz.AI — RAG Digital Sommelier](https://github.com/vdfs89/Harmoniz.AI) · [live demo](https://harmonizai.streamlit.app/)
**Problem:** Choosing a wine from a large catalog is hard without a sommelier to ask.
**Solution:** RAG over a 570-wine catalog in ChromaDB, with three modes: chat, a LangChain agent with four tools, and a multi-LLM judge (GPT-4o-mini, Groq Llama, Gemini), which is still partially working.
**Impact:** Streamlit UI over a FastAPI service • optional LangSmith tracing
**Stack:** `Python` `LangChain` `ChromaDB` `FastAPI` `Streamlit`

### 📊 [RetentIA — Churn Prediction ML System](https://github.com/vdfs89/RetentIA)
**Problem:** Customer churn detected too late to act.
**Solution:** MLP PyTorch model with FastAPI serving and MLflow experiment tracking.
**Impact:** 89.8% recall at a cost-weighted threshold • ROC-AUC 0.845, nearly identical to XGBoost (the value is the threshold, not the architecture) • MLflow tracking • Prometheus metrics • CI
**Stack:** `PyTorch` `FastAPI` `MLflow` `XGBoost` `Python` `Docker`

---

### 🛒 [TwinRank AI — Two-Tower Recommender](https://github.com/vdfs89/TwinRankAI)
**Problem:** Popularity-based recommendation systems collapse into generic suggestions and fail at real personalization.
**Solution:** Two-Tower neural collaborative filtering with a versioned, reproducible training pipeline.
**Impact:** Recall@10 of 0.123 vs 0.0034 for the popularity baseline (part of the gain is repeated items; the model still leads on pure discovery) • DVC-tracked datasets • MLflow experiment tracking • FastAPI serving
**Demo:** [live app](https://twinrankai.streamlit.app/) · [video walkthrough](https://youtu.be/YUeemzMXzqA)
**Stack:** `PyTorch` `Two-Tower NN` `FastAPI` `DVC` `MLflow`

### ⚙️ VektorWork — Privacy-First Multi-Agent Platform *(private repository)*
**Problem:** AI tools for careers and freelancing send sensitive data, like CVs and expectations, to third-party clouds.
**Solution:** FastAPI backend with LangGraph agent graphs, local models on Ollama, ChromaDB retrieval (RAG), an MCP client, Whisper voice input and a Flutter app.
**Impact:** Local-first execution for personal data • JWT auth and WebSockets • 140+ tests
**Stack:** `FastAPI` `LangGraph` `Ollama` `ChromaDB` `Flutter` `Docker`

### 🏥 [AIClinicOS — Clinic Management SaaS](https://ai-clinic-os.vercel.app/) *(private repository)*
**Problem:** Modern clinics juggle patient data across disconnected tools, costing time on every appointment.
**Solution:** Clinic operating system: Next.js 16 + TypeScript frontend, FastAPI backend, Supabase Postgres with per-clinic row-level security and n8n workflows (WhatsApp reminders).
**Impact:** RAG copilot that validates its own citations • ICD-10/11 support • immutable, hash-chained clinical audit log • 600+ tests. The repo documents its remaining pilot-stage gaps openly.
**Stack:** `Next.js` `TypeScript` `FastAPI` `Supabase` `n8n`

### 🏢 [Rankium Systems — Multi-Tenant B2B Platform](https://rankiumsystems.com.br/)
**Problem:** B2B service operations need one governed platform for leads, contracts and payments, with each organization's data kept apart.
**Solution:** Core platform with identity, organizations, RBAC, billing and audit trail, plus pluggable suites for agency, marketplace and CRM work.
**Impact:** Live in production • Stripe Connect escrow • real-time chat • 261 cross-tenant isolation checks passing on a test database (row-level security is written and validated, not yet enabled in production)
**Stack:** `FastAPI` `Next.js` `PostgreSQL` `Redis` `Stripe`

### 🩺 [VITORIUM — MLOps Pipeline for Medical Text](https://github.com/vdfs89/vitorium-mednlp-mlops)
**Problem:** A hospital needs incoming medical reports triaged by urgency, with a model that can be retrained, monitored and served fast.
**Solution:** TF-IDF and logistic regression baseline served by FastAPI, exported to ONNX Runtime, retrained through an Airflow DAG and monitored with Prometheus and Grafana.
**Impact:** p95 API latency of 3.07 ms on the baseline • macro F1 0.62 on heuristic urgency labels (didactic mapping, not clinical) • CI with lint, tests and image build
**Stack:** `Python` `FastAPI` `ONNX` `Airflow` `Docker` `Prometheus`

### 🏋️ Corpo em Ação — Workout Tracker
**Problem:** Generic training apps ignore the user's goal and equipment, and give no clear view of progress.
**Solution:** Flutter app with personalized plans, timer-driven sessions, progress charts and AI suggestions with an offline fallback.
**Stack:** `Flutter` `Dart` `Hive` `OpenAI API`

---

## 🛠️ Core Stack

| Domain | Technologies |
|---|---|
| **AI & Agents** | LangChain, LangGraph, RAG (ChromaDB), Ollama, multi-provider LLM fallback |
| **Backend** | Python, FastAPI, Async, REST APIs |
| **ML/MLOps** | PyTorch, Scikit-learn, MLflow, XGBoost, Docker |
| **Databases** | PostgreSQL, MongoDB, ChromaDB, Vector DBs |
| **Cloud & DevOps** | AWS, Azure, Google Cloud, Docker, GitHub Actions, CI/CD |
| **Frontend** | React, Node.js, Flutter / Dart |

---

## 📊 GitHub Activity

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=vdfs89&show_icons=true&theme=dark&hide_border=true&count_private=true&rank_icon=github" alt="GitHub Stats" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=vdfs89&layout=compact&theme=dark&hide_border=true&langs_count=8" alt="Top Languages" />
</p>

<p align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user=vdfs89&theme=dark&hide_border=true" alt="GitHub Streak" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/vdfs89/vdfs89/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/vdfs89/vdfs89/output/github-contribution-grid-snake.svg" />
    <img src="https://raw.githubusercontent.com/vdfs89/vdfs89/output/github-contribution-grid-snake.svg" alt="Contribution graph snake animation" />
  </picture>
</p>

---

## 💬 Currently

- 🔭 **B.Sc. Computer Science** (final year) + **Postgrad ML Engineering @ FIAP**
- 🎯 Focused on: a junior full stack / AI developer role, remote
- 🌎 **Open to:** International remote • AI Engineer • ML Engineer • Backend Python
- 💼 **Hire me:** [vitorsilva.page](https://vitorsilva.page) • [LinkedIn](https://linkedin.com/in/vitorsilva-aieng)

---

<p align="center">
  <i>"The maturity of someone who operated systems that cannot stop — applied to reliable AI agents for the real world."</i>
</p>
