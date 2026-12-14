<p align="center">
  <img src="./assets/header.jpeg" alt="PROJECT.EXE — pixel-art hands reaching toward a retro computer window" width="60%" />
</p>

<h1 align="center">Hey, I'm Isaack 👋</h1>

<p align="center">
  <b>Machine Learning Engineer</b> in Dar es Salaam, Tanzania<br/>
  I build medical AI that runs offline, on the phone already in the clinic, and the software it needs to be used.
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=VT323&size=26&duration=2600&pause=900&color=FFFFFF&center=true&vCenter=true&width=640&height=40&lines=%3E%20breast%20ultrasound%20AI%20%E2%80%94%2093%25%20sensitivity%2C%20fully%20offline;%3E%20PyTorch%20%E2%86%92%20ONNX%20%E2%86%92%20a%20phone%20with%20no%20signal;%3E%20LLM%20agents%20that%20know%20where%20to%20stop;%3E%20open%20to%20ML%20%2F%20AI%20roles%20%E2%80%94%20remote%20or%20relocating" />
    <img alt="breast ultrasound AI — 93% sensitivity, fully offline" src="https://readme-typing-svg.demolab.com?font=VT323&size=26&duration=2600&pause=900&color=000000&center=true&vCenter=true&width=640&height=40&lines=%3E%20breast%20ultrasound%20AI%20%E2%80%94%2093%25%20sensitivity%2C%20fully%20offline;%3E%20PyTorch%20%E2%86%92%20ONNX%20%E2%86%92%20a%20phone%20with%20no%20signal;%3E%20LLM%20agents%20that%20know%20where%20to%20stop;%3E%20open%20to%20ML%20%2F%20AI%20roles%20%E2%80%94%20remote%20or%20relocating" />
  </picture>
</p>

<p align="center">
  <a href="https://isaackjoshua.com"><img src="https://img.shields.io/badge/isaackjoshua.com-000000?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Website" /></a>
  <a href="https://www.linkedin.com/in/isaack-joshua-7277ba29a"><img src="https://img.shields.io/badge/LinkedIn-000000?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:isaackjoshua23@gmail.com"><img src="https://img.shields.io/badge/Say%20hello-000000?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://isaackjoshua.com/Isaack_Joshua_Lukumay_CV.pdf"><img src="https://img.shields.io/badge/%E2%86%93%20CV-FFFFFF?style=for-the-badge" alt="Download CV" /></a>
</p>

<table align="center">
  <tr>
    <td align="center" width="25%"><h3>93%</h3><sub>sensitivity, on-device<br/>breast cancer screening</sub></td>
    <td align="center" width="25%"><h3>0.96</h3><sub>AUROC on 1,578<br/>ultrasound images</sub></td>
    <td align="center" width="25%"><h3>10,470</h3><sub>Tanzanian retinal images<br/>across 3 foundation models</sub></td>
    <td align="center" width="25%"><h3>~700</h3><sub>guests checked in at one event<br/>on software I built</sub></td>
  </tr>
</table>

## 🌍 The short version

Most AI is built assuming fast internet, a GPU in the cloud and a specialist down the hall. The clinics I work with in Tanzania usually have none of those. So I train models in **PyTorch**, shrink them to **ONNX** and ship them inside **Flutter** apps that work with no signal at all, then check them against the people who'll actually use them.

I also like building whatever goes around the model: **FastAPI** backends, **LLM agents** with hard limits on what they can touch, and products for people in East Africa, from mobile-money escrow to a Swahili WhatsApp bot.

> *Models should ship, not just score.*

## ⚡ Right now · December 2026

- 🩺 **Mwana AI** is being tested in hospital settings. It's on Android and iOS now, with live capture from a Butterfly iQ probe and on-device clinical reports written by Gemma 4.
- 👁️ Benchmarking **RETFound, DINOv2 and MedSigLIP** for diabetic retinopathy on 10,470 Tanzanian fundus images
- 🛠️ Technical Lead on **AssetMeneja**, a maintenance platform for hospitals, getting its first two hospitals live
- 💸 Building **[FinPlan](https://github.com/Isaackjoshua/FinPlan)**: you bring your own AI agent over MCP, and the platform keeps your financial plan and does the maths
- 🧪 Spent the autumn on Kaggle's **[CASMI 2026](https://github.com/Isaackjoshua/casmi-2026)**, identifying molecules from mass spectra
- 🎓 Graduated with a **B.Sc. (Hons) in Computer Science, First Class**, from St. Joseph University in Tanzania

## 🧠 Things I've built

<table>
  <tr>
    <td width="50%" valign="top">

### [Mwana AI](https://isaackjoshua.com/projects/mwana-ai)
<sub>ON-DEVICE BREAST ULTRASOUND SCREENING · ETH LAB, MUHAS</sub>

A multitask ResNet50 U-Net that classifies lesions into BI-RADS categories, outlines the region of interest and writes a structured clinical report. **Everything runs on the phone. No patient data ever leaves it.**

`PyTorch` `ONNX Runtime` `Flutter` `Gemma 4`

[Case study →](https://isaackjoshua.com/projects/mwana-ai) · [iOS app →](https://github.com/Isaackjoshua/mwana-ai-ios) · [Model →](https://github.com/Isaackjoshua/Breast_Ultrasound_Images_Model)

</td>
    <td width="50%" valign="top">

### [FinPlan](https://github.com/Isaackjoshua/FinPlan)
<sub>PERSONAL FINANCE · AI AGENTS OVER MCP</sub>

You connect your own AI agent and it builds and keeps a financial plan with you. **The agent does the thinking and the platform does the arithmetic**, so the numbers can't be made up. It has 30 MCP tools behind OAuth, versioned plans and an undo button for anything the agent changes.

`TypeScript` `MCP` `OAuth` `PostgreSQL`

[Repo →](https://github.com/Isaackjoshua/FinPlan)

</td>
  </tr>
  <tr>
    <td width="50%" valign="top">

### [Triage](https://github.com/Isaackjoshua/Triage)
<sub>AI AGENT · MACHINE DIAGNOSTICS</sub>

Point it at a broken computer. It runs tiered diagnostics, fixes the software problems it safely can and hands hardware or risky problems to a person. **What it's allowed to touch is set by the architecture, not left to the prompt.**

`Python` `LLM tool-use` `Cross-platform`

[Repo →](https://github.com/Isaackjoshua/Triage) · [Why it's built this way →](https://isaackjoshua.com/blog/safety-boundaries-for-agents)

</td>
    <td width="50%" valign="top">

### [Lyceum](https://github.com/Isaackjoshua/Lyceum)
<sub>LLM APP · AI TUTOR FOR THE DESKTOP</sub>

Turns any LLM into a patient tutor that explains, works examples and asks follow-up questions instead of just handing over the answer. **Bring your own key and model** (Claude, GPT, Kimi or a local one), so you're never tied to one vendor.

`TypeScript` `Electron` `React`

[Repo →](https://github.com/Isaackjoshua/Lyceum) · [Case study →](https://isaackjoshua.com/projects/lyceum)

</td>
  </tr>
  <tr>
    <td width="50%" valign="top">

### [Lina](https://github.com/Isaackjoshua/Lina)
<sub>LLM PIPELINE · OPPORTUNITIES FOR TANZANIAN YOUTH</sub>

A free site in Swahili and English that lists verified scholarships, jobs and programmes for young Tanzanians. Claude reads official sources, **quality gates and a golden eval set check every extraction**, and a person approves each listing before it goes live.

`Python` `FastAPI` `Next.js` `Claude API`

[Repo →](https://github.com/Isaackjoshua/Lina) · *in progress*

</td>
    <td width="50%" valign="top">

### [Amana · Escrow](https://github.com/Isaackjoshua/Escrow)
<sub>BACKEND · MOBILE-MONEY ESCROW FOR EAST AFRICA</sub>

Holds the money until the buyer confirms delivery. Deposits and payouts go through M-Pesa, Tigo Pesa and Airtel Money, with **an SMS OTP on every financial action**, atomic state changes, an append-only audit log and signed webhooks.

`TypeScript` `Express` `PostgreSQL` `Redis` `Docker`

[Repo →](https://github.com/Isaackjoshua/Escrow) · [Case study →](https://isaackjoshua.com/projects/amana)

</td>
  </tr>
</table>

<details>
<summary><b>More projects</b></summary>
<br/>

| Project | What it does | Stack |
| :-- | :-- | :-- |
| [**TB-Classifier**](https://github.com/Isaackjoshua/TB-Classifier) | Screens chest X-rays for tuberculosis, with a Streamlit app and a reproducible training script | TensorFlow · Keras |
| [**Afya-Predict**](https://github.com/Isaackjoshua/Afya_Predict) | Early warning for disease outbreaks in Tanzania, combining health-facility, climate and mobility data | Python · ML |
| [**CASMI 2026**](https://github.com/Isaackjoshua/casmi-2026) | Kaggle entry that ranks likely molecules (as SMILES) from LC-MS/MS spectra, retrieving from a 28 GB PubChem pool | PyTorch · RDKit |
| [**DICOM → Video**](https://github.com/Isaackjoshua/DICOM) | Turns multi-frame DICOM studies into MP4, AVI or MKV with correct windowing and frame rate | PyQt6 · pydicom · FFmpeg |
| [**Image_info_Extractor**](https://github.com/Isaackjoshua/Image_info_Extractor) | Reads echocardiogram reports with Claude vision and writes one tidy Excel row per patient | Python · Claude API |
| [**muungano-bot**](https://github.com/Isaackjoshua/muungano-bot) | A Swahili WhatsApp bot that answers questions about the Union from a vetted knowledge base | FastAPI · Twilio · Gemini |
| [**Izy**](https://github.com/Isaackjoshua/Izy) | A small always-on-top mascot that notices when you drift off task and holds your reminders | Python |

</details>

## 💼 Where I've worked

<details open>
<summary><b>Machine Learning Engineer</b> · ETH Lab (Emerging Technologies for Healthcare), MUHAS · <i>Mar 2025 – present</i></summary>
<br/>

- Built **Mwana AI**, from a model trained on 1,578 images to a tested, fully offline app for Android and iOS
- Fine-tuning and comparing **RETFound, DINOv2 and MedSigLIP** for diabetic retinopathy, with patient-level splits so no patient appears in both training and test data
- Trained a CNN that detects **TB/HIV co-infection** on chest X-rays, explained with Grad-CAM and evaluated across demographic subgroups
- Used transfer learning on cardiac imaging to help predict dilated cardiomyopathy, and led data extraction for a multi-institution respiratory study

</details>

<details>
<summary><b>Technical Lead</b> (contract) · AssetMeneja, hospital maintenance platform · <i>Oct 2026 – present</i></summary>
<br/>

- Took an AI-built prototype to production. It's live with one organisation, and two hospitals are being onboarded.
- Ran a security audit with live privilege-escalation tests and fixed every finding, including role-based access on 41 write endpoints
- Built preventive maintenance, SLA tracking, MTBF/MTTR metrics and IEC 62353 electrical-safety records

</details>

<details>
<summary><b>Co-founder &amp; CTO</b> · Sora Events · <i>Dec 2025 – present</i></summary>
<br/>

- Built the whole platform: personalised invitations sent over WhatsApp and SMS, each with its own QR entry code
- Ran check-in at 6 events, the largest with about 700 guests

</details>

## ✍️ Writing

- [**Shipping Models Past the Notebook**](https://isaackjoshua.com/blog/shipping-models-past-the-notebook): a model that scores well isn't a system yet. This is what has to exist around it.
- [**Designing Out the Network: ONNX and On-Device Inference**](https://isaackjoshua.com/blog/onnx-on-device-inference-tanzania): why connectivity is the first assumption I remove
- [**Safety Lives in the Action Set, Not the Prompt**](https://isaackjoshua.com/blog/safety-boundaries-for-agents): building an LLM agent that repairs real machines

## 🧰 Tools I reach for

**Models** &nbsp;
![PyTorch](https://img.shields.io/badge/PyTorch-000000?style=flat-square&logo=pytorch&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-000000?style=flat-square&logo=tensorflow&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging%20Face-000000?style=flat-square&logo=huggingface&logoColor=white)
![ONNX](https://img.shields.io/badge/ONNX-000000?style=flat-square&logo=onnx&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-000000?style=flat-square&logo=scikitlearn&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-000000?style=flat-square&logo=pandas&logoColor=white)

**LLMs &amp; agents** &nbsp;
![Claude API](https://img.shields.io/badge/Claude%20API-000000?style=flat-square&logo=anthropic&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-000000?style=flat-square&logo=modelcontextprotocol&logoColor=white)
![Gemma](https://img.shields.io/badge/Gemma-000000?style=flat-square&logo=googlegemini&logoColor=white)

**Backend** &nbsp;
![Python](https://img.shields.io/badge/Python-000000?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-000000?style=flat-square&logo=fastapi&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-000000?style=flat-square&logo=typescript&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-000000?style=flat-square&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-000000?style=flat-square&logo=redis&logoColor=white)

**Apps &amp; shipping** &nbsp;
![Flutter](https://img.shields.io/badge/Flutter-000000?style=flat-square&logo=flutter&logoColor=white)
![React](https://img.shields.io/badge/React-000000?style=flat-square&logo=react&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white)
![Electron](https://img.shields.io/badge/Electron-000000?style=flat-square&logo=electron&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-000000?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-000000?style=flat-square&logo=linux&logoColor=white)

## 📈 On GitHub

<p align="center">
  <img height="165" alt="GitHub stats" src="./profile/stats.svg" />
  <img height="165" alt="Top languages" src="./profile/top-langs.svg" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Isaackjoshua/Isaackjoshua/output/snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Isaackjoshua/Isaackjoshua/output/snake-light.svg" />
    <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/Isaackjoshua/Isaackjoshua/output/snake-light.svg" />
  </picture>
</p>

## 🤝 Let's talk

I'm open to **full-time ML / AI engineering roles**, remote anywhere or with relocation, and to contract work that sits close to the models. I'm on East Africa Time (UTC+3), which overlaps the whole European workday and US East Coast mornings.

If you're working on something where the model has to hold up outside the lab, in a clinic, on a cheap phone or with no network, I'd love to hear about it. I'm also happy to talk about medical imaging, on-device ML or agent design, whether or not there's a job attached. Say hi at **[isaackjoshua23@gmail.com](mailto:isaackjoshua23@gmail.com)** or on [LinkedIn](https://www.linkedin.com/in/isaack-joshua-7277ba29a).

<br/>

<p align="center"><sub><code>PROJECT.EXE</code> exited with status 0 · made with ☕ in Dar es Salaam, Tanzania · Karibu! 🇹🇿</sub></p>
