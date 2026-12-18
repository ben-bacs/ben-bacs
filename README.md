<div align="center">

<!-- Animated Wave Header -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=200&section=header&text=Benedict%20Neil%20D.%20Bacud&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Backend%20Development%20%C2%B7%20Application%20Security%20%C2%B7%20Systems&descAlignY=58&descSize=16" alt="Benedict Neil D. Bacud Header" width="100%" />

<!-- Animated Typing Intro -->
<a href="https://ben-bacs.github.io/Portfolio/">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=3200&pause=1000&color=58A6FF&center=true&vCenter=true&multiline=false&width=640&height=45&lines=BSIT+Student+%40+West+Visayas+State+University;Backend+Developer+%26+AppSec+Enthusiast;Building+with+Rust%2C+Go+%26+PostgreSQL;Open+for+Commissions+%26+Custom+Projects;Anything+is+possible+if+you're+curious+enough" alt="Typing SVG" />
</a>

<br />

<!-- Clickable Quick Actions & Live Visitor Counter -->
<p align="center">
  <a href="https://ben-bacs.github.io/Portfolio/">
    <img src="https://img.shields.io/badge/Portfolio-Visit%20Site-1f6feb?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio" />
  </a>
  <a href="https://ben-bacs.github.io/Portfolio/Benedict_Neil_Bacud_CV.pdf">
    <img src="https://img.shields.io/badge/Resume-CV%20(PDF)-30363d?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Curriculum Vitae PDF" />
  </a>
  <a href="https://github.com/ben-bacs/ben-bacs/issues/new?template=commission.yml">
    <img src="https://img.shields.io/badge/Commissions-Request%20a%20Build-2ea043?style=for-the-badge&logo=rocket&logoColor=white" alt="Request a Commission" />
  </a>
  <a href="mailto:benedictneilbacud@gmail.com">
    <img src="https://img.shields.io/badge/Email-Contact%20Me-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=ben-bacs&label=Profile+Views&color=0e75b6&style=for-the-badge" alt="Profile Views" />
</p>

<br />

<!-- Auto-Updating Terminal Profile Card (adapts to light/dark theme) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/terminal-card-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/terminal-card-light.svg" />
  <img alt="ben-bacs Terminal Profile Card" src="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/terminal-card-dark.svg" width="100%" />
</picture>

</div>

---

## About Me

> *"Anything is possible if you're curious enough."*

I'm **Benedict Neil D. Bacud**, a BSIT (Network & Information Security) student at **West Visayas State University** (Iloilo City, Philippines) focused on **backend development**, **application security**, and **systems-minded engineering**. I enjoy working close to the metal with **Rust**, **Go**, and **PostgreSQL**, while also crafting fast, local-first desktop and web tools.

- **Core Focus:** Backend APIs, resilient persistence, sandboxing, and application security
- **Currently Building:** Browser Linux sandboxes ([SHELLGROUND](https://github.com/LINUX-PROJECTS-BENSOY/shellground)), native desktop utilities ([Tauri](https://v2.tauri.app/) + Rust), and privacy-first web apps
- **Reach Me:** [benedictneilbacud@gmail.com](mailto:benedictneilbacud@gmail.com) · [Portfolio](https://ben-bacs.github.io/Portfolio/) · [1-Click Commission Form](https://github.com/ben-bacs/ben-bacs/issues/new?template=commission.yml)

---

## Featured Projects

| Project | What It Does | Stack |
| :--- | :--- | :--- |
| [**SHELLGROUND**](https://github.com/LINUX-PROJECTS-BENSOY/shellground) | Browser-based Linux command training platform with WASIX sandboxing | `TypeScript` `WASIX` `Linux` |
| [**RESONA**](https://github.com/ben-bacs/RESONA) | Music-reactive ambient idle visualizer for Windows 11 using native WASAPI loopback audio capture and hardware-accelerated shaders | `Rust` `Tauri v2` `React` `TypeScript` `WebGL2` |
| [**AutoRest**](https://github.com/ben-bacs/Sleep-Tracker) | 100% private, local-first sleep tracking & sleep debt analytics PWA with an OLED dashboard and synthesized soundscapes | `TypeScript` `Web Audio API` `SVG` `PWA` |
| [**Portfolio**](https://ben-bacs.github.io/Portfolio/) ([Repo](https://github.com/ben-bacs/Portfolio)) | Personal engineering portfolio in a Technical Blueprint layout with live Manila telemetry and interactive contribution matrix | `TypeScript` `React` `Vite` `Canvas2D` |
| [**BSIT 4B NIS/ST Hub**](https://ben-bacs.github.io/bsit4b-nis-st/) ([Repo](https://github.com/ben-bacs/bsit4b-nis-st)) | Interactive study reader and slide deck hub covering 479 slides across Cyberforensics (`CIT 245`) and IAS 2 (`CIT 220`) | `TypeScript` `React` `GitHub Pages` |

<details>
<summary><b>Click to peek under the hood of my projects</b></summary>

- **SHELLGROUND (`TypeScript` + `WASIX` + `Linux`)**
  - Trains Linux command fluency directly in the browser using isolated WASIX sandboxing — no VM setup or host OS management required.
- **RESONA (`Rust` + `Tauri v2` + `WebGL2`)**
  - Direct Windows **WASAPI loopback** capture via the `windows` crate — zero microphone permissions needed.
  - Native Rust DSP pipeline featuring a **64-band logarithmic FFT filterbank**, Hann windowing, `-60/-66 dBFS` activity hysteresis, and adaptive transient onset detection.
  - Decoupled WebGL2 shader runtime with 8 launch scenes and **atomic filesystem persistence** (`.tmp` write, sync, `.bak` rollback, `.corrupt` quarantine, and monotonic revision counters).
- **AutoRest / Sleep-Tracker (`TypeScript` + `Web Audio API`)**
  - **14-day rolling sleep debt ("Sleep Bank %")**, composite sleep ratings, physiological readiness score, and 90-minute ultradian cycle calculator.
  - Procedural **Web Audio API** synthesizer generating Pink Noise, Brown Noise, Rain, and Ocean Waves offline with zero external audio files.

</details>

---

## Open Source Contributions

| Repository | Pull Request | Focus |
| :--- | :--- | :--- |
| **mealie-recipes/mealie** | [**#8984**](https://github.com/mealie-recipes/mealie/pull/8984) (`Merged`) | `fix: pass column aliases when filtering recipe suggestions` |
| **calcom/cal.diy** | [**#30158**](https://github.com/calcom/cal.diy/pull/30158) (`Security`) | `fix(security): validate ICS and avatar fetch URLs` |

---

## Tech Stack & Toolbox

**Core Backend & Systems**

![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**Frontend & Desktop**

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Tauri](https://img.shields.io/badge/Tauri-24C8DB?style=for-the-badge&logo=tauri&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![WebGL2](https://img.shields.io/badge/WebGL2-990000?style=for-the-badge&logo=webgl&logoColor=white)

**Security & Dev Tooling**

![Application Security](https://img.shields.io/badge/AppSec-OWASP-000000?style=for-the-badge&logo=owasp&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

---

## Commissions & Custom Projects

<details open>
<summary><b>Need something built? Click to expand what I take on (Anything goes)</b></summary>

I take on **commissions and custom projects** — from backend infrastructure to quick utilities and academic builds. Anything goes, let's build it.

- **Backend APIs & Databases** — REST/RPC services, authentication flows, and PostgreSQL schema design in **Rust** or **Go**
- **Desktop & Web Applications** — Lightweight native **Tauri** apps, **React / TypeScript** frontends, and offline-first PWAs
- **Security & Tooling** — Input validation hardening, secure persistence, CLI utilities, and workflow automation
- **Custom & Student Projects** — Prototypes, capstone builds, debugging, and clean documentation

<p align="left">
  <a href="https://github.com/ben-bacs/ben-bacs/issues/new?template=commission.yml">
    <img src="https://img.shields.io/badge/Open%20Commission%20Form-1--Click%20Brief-2ea043?style=for-the-badge&logo=github&logoColor=white" alt="Open Commission Form" />
  </a>
  <a href="mailto:benedictneilbacud@gmail.com?subject=Project%20Commission%20Inquiry">
    <img src="https://img.shields.io/badge/Start%20a%20Conversation-Email%20Me-1f6feb?style=for-the-badge&logo=gmail&logoColor=white" alt="Start a Conversation" />
  </a>
</p>

</details>

---

## Live GitHub Activity

<!-- Animated Contribution Snake (auto-adapts to GitHub light/dark theme) -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/github-contribution-grid-snake.svg" />
  </picture>
</div>

<br />

<!-- Self-Hosted 90-Day Contribution Activity Graph (auto-adapts to light/dark theme) -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/activity-graph-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/activity-graph-light.svg" />
    <img alt="90-Day Contribution Activity Graph" src="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/activity-graph-dark.svg" width="100%" />
  </picture>
</div>

<br />

<details>
<summary><b>3D Isometric Contribution Calendar</b></summary>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/profile-night-green.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/profile-green.svg" />
    <img alt="3D Isometric Contribution Calendar" src="https://raw.githubusercontent.com/ben-bacs/ben-bacs/output/profile-night-green.svg" width="100%" />
  </picture>
</div>

</details>

<details>
<summary><b>Recent Public Activity</b></summary>

<!-- RECENT-ACTIVITY:START -->
- `2026-11-27` — Starred [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX)
- `2026-11-25` — Pushed commits to [ben-bacs/Portfolio](https://github.com/ben-bacs/Portfolio)
- `2026-10-03` — Updated repository [ben-bacs/RESONA](https://github.com/ben-bacs/RESONA)
- `2026-09-25` — Updated repository [ben-bacs/wellness-journal-presentation](https://github.com/ben-bacs/wellness-journal-presentation)
- `2026-09-25` — Updated repository [ben-bacs/Sleep-Tracker](https://github.com/ben-bacs/Sleep-Tracker)
<!-- RECENT-ACTIVITY:END -->

</details>

<details open>
<summary><b>Live GitHub Stats, Streak & Languages</b></summary>

<div align="center">
  <a href="https://github.com/ben-bacs?tab=repositories">
    <img height="165" src="https://github-readme-stats.vercel.app/api?username=ben-bacs&show_icons=true&theme=tokyonight&hide_border=true" alt="ben-bacs GitHub Stats" />
  </a>
  <a href="https://github.com/ben-bacs">
    <img height="165" src="https://github-readme-streak-stats.herokuapp.com/?user=ben-bacs&theme=tokyonight&hide_border=true" alt="ben-bacs GitHub Streak" />
  </a>
</div>

<div align="center">
  <a href="https://github.com/ben-bacs?tab=repositories">
    <img height="150" src="https://github-readme-stats.vercel.app/api/top-langs/?username=ben-bacs&layout=compact&theme=tokyonight&hide_border=true" alt="ben-bacs Top Languages" />
  </a>
</div>

</details>

<!-- Matching Wave Footer -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:161b22,100:1f6feb&height=100&section=footer" alt="Footer Wave" width="100%" />
