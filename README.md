<div align="center">

<a href="https://naveendhaterwal.vercel.app"><img src="assets/hero.svg" width="100%" alt="Naveen Kumar, AI and full-stack engineer. Nosa turns a Discord question into an answer. SolUPI turns any UPI QR into a Solana devnet payment with a receipt. The Credit Risk Engine turns a loan application into a decision with reasons."></a>

<br/>

**I build AI agents, machine learning systems and Solana payments, and take them all the way to a working product.**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/naveen-kumar-4217931ab/)
[![Portfolio](https://img.shields.io/badge/Portfolio-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://naveendhaterwal.vercel.app)
[![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:naveen.kumar2024@nst.rishihood.edu.in)
[![Book a call](https://img.shields.io/badge/Book_a_call-FF4A1C?style=for-the-badge)](https://cal.com/naveen-dhaterwal-mwzhzf)
[![X](https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/Naveen_dhterwal)

</div>

---

## 👋 Now

- **AI Intern at Nosana** since July 2026, working on Nosa, the AI support agent that answers the community's technical questions in Discord
- **Building SolUPI**, an Android app that pays any UPI QR in India with a Solana token
- **Third-year B.Tech Data Science student** at Newton School of Technology, Rishihood University
- **Open-source contributor at Alby**, with four merged pull requests in Bitcoin Lightning tools

See it all in motion at **[naveendhaterwal.vercel.app](https://naveendhaterwal.vercel.app)**.

---

## 🚀 Featured Projects

### 🤖 Nosa: Nosana's AI support agent

My internship work. Nosa answers the community's technical questions in Discord, and stays quiet when a team member is already helping.

- **Long threads:** I added conversation summaries, so it keeps the point without rereading every message
- **Screenshots:** I added image understanding, so an error in a picture can be read and answered like text
- **Learning from ratings:** I built the feedback dashboard the team uses to review answers
- **Stack:** TypeScript · AI SDK · PostgreSQL · Drizzle · Discord API · RAG

[![About](https://img.shields.io/badge/Read_more-FF4A1C?style=for-the-badge)](https://naveendhaterwal.vercel.app/projects/nosa)

### 💸 SolUPI: pay any UPI QR with a Solana token

<img src="assets/solupi-flow.svg" width="100%" alt="How a SolUPI payment works: scan the shop's QR, check the price and the token's safety, sign in your wallet, then the backend verifies it on-chain.">

Nearly every shop in India takes UPI, and almost none take crypto. SolUPI scans the shop's own QR and pays from your wallet.

- **One atomic transaction:** the token swap and the payment succeed together or not at all
- **Verified on-chain:** the backend checks the signer, exact amounts and payment ID before marking anything paid
- **Spend Guard:** checks a token's liquidity, holders and safety before you sign
- **Fast delivery:** **15 signed Android releases in 7 days** through GitHub Actions, with 141 passing backend tests
- **Status:** real Solana **devnet** transactions; the rupee payout to the shop is simulated
- **Stack:** React Native · Expo · TypeScript · Express · PostgreSQL · Solana · Mobile Wallet Adapter

[![Source](https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github)](https://github.com/naveendhaterwal/solupi-seeker)
[![Demo](https://img.shields.io/badge/Live_Demo-FF4A1C?style=for-the-badge&logo=vercel&logoColor=white)](https://sol-upi-v3.vercel.app)

### 🔍 Card Fraud Triage: learning what normal looks like

Built in a team of five. It trains only on legitimate payments, then ranks new ones by how unusual they are.

- **Fraud caught:** **75.7% → 81.1%** (56 to 60 of 74) within a 0.5% false-alarm budget, missing 22% fewer
- **Ranking:** ROC-AUC **0.923 → 0.965**, and real fraud in the top 25 alerts **72% → 96%**
- **Honest testing:** split by time to prevent leakage, with 95% bootstrap confidence intervals
- **Stack:** Python · PyTorch · scikit-learn

[![Source](https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github)](https://github.com/naveendhaterwal/Card_Fraud_Triage)

### 🧠 Credit Risk Engine: lending decisions with reasons

Built in a team of four. Hard bank rules run first, three models score the applicant, and agents write the recommendation.

- **Ensemble:** ROC-AUC **0.74 → 0.81** over logistic regression alone, on 24,910 held-out loans
- **Calibrated:** random forest's probability error (Brier score) cut by **40%**
- **Knows when it's unsure:** wide disagreement between the models is flagged for review
- **Explained:** a LangGraph workflow looks up lending policies and recommends approve, reject or manual review
- **Stack:** Python · FastAPI · scikit-learn · LangGraph · Groq · Qdrant · Next.js

[![Source](https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github)](https://github.com/naveendhaterwal/AI-Powered-Credit-Risk-Engine)
[![Demo](https://img.shields.io/badge/Live_Demo-FF4A1C?style=for-the-badge&logo=vercel&logoColor=white)](https://gen-ai-2.vercel.app/)

### 🧩 Nosana Skills: teach a coding agent to use GPUs

One command installs 14 skills that show agents such as Claude Code and Cursor how to deploy and debug AI workloads on Nosana.

```bash
npx nos-skill@beta add-all nos
```

- **Tested widely:** every change builds on Linux, macOS and Windows, across three Node.js versions
- **Stack:** TypeScript · Node.js · Zod · Next.js · GitHub Actions

[![Source](https://img.shields.io/badge/Source-181717?style=for-the-badge&logo=github)](https://github.com/naveendhaterwal/nos-skill-npm)
[![Demo](https://img.shields.io/badge/Live_Demo-FF4A1C?style=for-the-badge&logo=vercel&logoColor=white)](https://nosana-skill.vercel.app)

---

## 🛠️ Tech Stack

<details>
<summary><b>Frontend</b></summary>
<br/>

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Framer Motion](https://img.shields.io/badge/Framer_Motion-0055FF?style=for-the-badge&logo=framer&logoColor=white)

</details>

<details>
<summary><b>Backend</b></summary>
<br/>

![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)

</details>

<details>
<summary><b>AI / ML</b></summary>
<br/>

![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-FF6F61?style=for-the-badge&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Groq](https://img.shields.io/badge/Groq_API-00B4D8?style=for-the-badge&logo=data:image/svg+xml;base64,&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)

</details>

<details>
<summary><b>Blockchain / Web3</b></summary>
<br/>

![Solana](https://img.shields.io/badge/Solana-9945FF?style=for-the-badge&logo=solana&logoColor=white)
![Web3.js](https://img.shields.io/badge/Solana_Web3.js-14F195?style=for-the-badge&logo=solana&logoColor=black)
![Bitcoin Lightning](https://img.shields.io/badge/Bitcoin_Lightning-F7931A?style=for-the-badge&logo=bitcoin&logoColor=white)

</details>

<details>
<summary><b>Databases</b></summary>
<br/>

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Vector DB](https://img.shields.io/badge/Vector_Embeddings-00D4FF?style=for-the-badge&logo=elasticsearch&logoColor=white)

</details>

<details>
<summary><b>DevOps / Cloud</b></summary>
<br/>

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonaws&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Cloudinary](https://img.shields.io/badge/Cloudinary-3448C5?style=for-the-badge&logo=cloudinary&logoColor=white)

</details>

---

## 🌍 Open Source

Four merged pull requests to [Alby](https://github.com/getAlby)'s Bitcoin Lightning tools:

| Project | What it does |
|---|---|
| [Alby Hub #2069](https://github.com/getAlby/hub/pull/2069) | Lets subwallet transfers carry your own message |
| [JS SDK #528](https://github.com/getAlby/js-sdk/pull/528) and [#524](https://github.com/getAlby/js-sdk/pull/524) | Connection strings checked up front, and one shared helper for payment hashes |
| [NWC Faucet #2](https://github.com/getAlby/nwc-faucet/pull/2) | Sends test sats to any Lightning address |

---

## 📅 Journey

- **2024:** started B.Tech Data Science at Newton School of Technology
- **2025:** full-stack internship at Advith ITeC, and the first version of SolUPI
- **2026:** open source at Alby, Credit Risk Engine, Nosana Skills, **AI internship at Nosana**, Card Fraud Triage, and SolUPI for Android

Problem solving: [LeetCode](https://leetcode.com/u/naveenkumar29052005/) · [Codeforces](https://codeforces.com/profile/naveenkumar2005)

---

<div align="center">

**Building something with AI agents, ML or payments? [Let's talk](https://cal.com/naveen-dhaterwal-mwzhzf).**

</div>
