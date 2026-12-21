<!--
  ╔══════════════════════════════════════════════╗
  ║                                              ║
  ║     N E X U S   /   A Z R I D A L I M I     ║
  ║                                              ║
  ║     Personal Engineering Portfolio           ║
  ║     Muhammad Azri                            ║
  ║                                              ║
  ╚══════════════════════════════════════════════╝
-->

<!-- ═══════════════ HERO ═══════════════ -->

<p align="center">
  <img
    src="./assets/hero.svg"
    width="100%"
    alt="Muhammad Azri — Data Engineering, IoT and Sustainable Innovation"
  />
</p>

<!-- ════════════ NAVIGATION ════════════ -->

<p align="center">
  <a href="https://azridalimi.github.io/"><img src="./assets/portfolio.svg" width="31%" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/muhammad-azri-224b6241a/"><img src="./assets/linkedin.svg" width="31%" alt="LinkedIn" /></a>
  <a href="https://github.com/azridalimi/azridalimi.github.io/blob/main/ACTIVITY_LOG.md"><img src="./assets/journal.svg" width="31%" alt="Activity Journal" /></a>
</p>

<!-- ════════════ 01 PROFILE ════════════ -->

<p align="center">
  <img
    src="./assets/section-profile.svg"
    width="100%"
    alt="01 — Profile"
  />
</p>

### From sensors to systems. From data to impact.

I'm **Muhammad Azri**, a Computer Science student at **Universiti Teknologi Malaysia (UTM)**, specialising in Data Engineering.

My journey into technology began with a curiosity about how physical devices interact with the digital world. Today, that curiosity drives my interest in **data pipelines, connected systems and cloud computing**.

Through projects like **AeroVision** and **HazeShield**, I explore how environmental data can inform better decisions in agriculture and sustainability.

<p align="center">
  <img
    src="./assets/profile-dashboard.svg"
    width="100%"
    alt="UTM Computer Science (Data Engineering) with Honours · MNRB Scholar since June 2025 · Selangor, Malaysia (UTC+08:00)"
  />
</p>

<br />

## `02` &nbsp; Selected Work

> Exploring the intersection of physical systems and digital intelligence.

<br />

### 01 / HazeShield Indoor Farm

<sub>ENVIRONMENTAL INTELLIGENCE &nbsp; / &nbsp; SMART AGRICULTURE &nbsp; / &nbsp; 2026</sub>

<p align="center">
  <a href="https://azridalimi.github.io/hazeshield-website/">
    <img src="./assets/hazeshield-prototype.png" width="80%" alt="HazeShield Indoor Farm prototype" />
  </a>
</p>

**An intelligent air filtration system designed to protect indoor crops from transboundary haze.**

HazeShield combines real-time environmental monitoring with automated filtration to investigate how air quality affects plant growth and energy consumption.

`ESP32-S3` `PMS5003` `DHT22` `HEPA` `Automation`

| | |
|:---|:---|
| **Team** | Verdanex |
| **Programme** | Global Sustainability Challenge 2026 |
| **Domain** | Green Technology & Smart Agriculture |
| **Estimated cost** | RM435 |

**[Explore project ↗](https://azridalimi.github.io/hazeshield-website/)**

<details>
<summary><strong>Technical architecture & experimental design</strong></summary>

<br />

#### The challenge

Transboundary haze reduces available sunlight and introduces fine particulate matter into growing environments, potentially affecting crop development.

#### System architecture

```mermaid
%%{init: {
  "theme": "base",
  "themeVariables": {
    "primaryColor": "#101C2C",
    "primaryTextColor": "#E2E8F0",
    "primaryBorderColor": "#22D3EE",
    "lineColor": "#60A5FA",
    "secondaryColor": "#1E1B4B",
    "tertiaryColor": "#0B1120",
    "fontFamily": "monospace"
  }
}}%%

flowchart LR

    A["PM2.5 Sensor"]
    B["Temperature & Humidity"]
    C["ESP32-S3"]
    D["Fan Controller"]
    E["HEPA Filtration"]
    F["Live Display"]
    G["Data Logging"]

    A --> C
    B --> C
    C --> D
    D --> E
    C --> F
    C --> G

    classDef sensor fill:#102A36,stroke:#22D3EE,color:#E2E8F0
    classDef core fill:#1E1B4B,stroke:#A78BFA,color:#F1F5F9
    classDef output fill:#102A28,stroke:#2DD4BF,color:#E2E8F0

    class A,B sensor
    class C core
    class D,E,F,G output
```

#### Hardware

| Component | Function |
|:---|:---|
| ESP32-S3 | Central processing |
| PMS5003 | Particulate monitoring |
| DHT22 | Temperature and humidity |
| 12V 80mm Fan | Controlled airflow |
| HEPA Filter | Particle filtration |
| Live Display | Environmental readings |

#### Experimental design

The proposed evaluation compares three growing conditions:

- Unfiltered environment
- Fixed-speed filtration
- Sensor-triggered automatic filtration

Evaluation metrics include PM2.5 concentration, energy consumption,
temperature, humidity, plant height and leaf count.

**Form factor:** Ø100 mm × 200 mm

<p align="center">
  <img src="./assets/verdanex-logo.png" width="150" alt="Verdanex" />
  <br />
  <sub>Innovating Today, Greening Tomorrow.</sub>
</p>

</details>

<br />

---

<br />

### 02 / AeroVision — AV-INOFARMING

<sub>CONNECTED AGRICULTURE &nbsp; / &nbsp; AI & IoT &nbsp; / &nbsp; 2025</sub>

<table>
  <tr>
    <td align="center" width="50%">
      <img src="./assets/av-inofarming-prototype.jpg" width="100%" alt="AeroVision prototype" />
      <br />
      <sub>01 — Physical Prototype</sub>
    </td>
    <td align="center" width="50%">
      <img src="./assets/av-inofarming-design.jpg" width="100%" alt="AeroVision SketchUp design" />
      <br />
      <sub>02 — Engineering Design</sub>
    </td>
  </tr>
</table>

**An AI-integrated vertical aeroponic farming system with sustainable CO₂ enrichment.**

As a co-creator of AeroVision, I worked with Team INOTECH on a smart farming concept that brings together environmental sensors, connected devices and cloud-based monitoring.

`ESP32` `SCD40` `IoT` `Cloud Dashboard` `AI` `Aeroponics`

| | |
|:---|:---|
| **Role** | Co-creator |
| **Team** | INOTECH |
| **Programme** | PPIPK 2025 |
| **Category** | Physical Product / Digital Integration |

<details>
<summary><strong>System architecture & sustainability</strong></summary>

<br />

#### The challenge

Limited agricultural land and resource constraints create a need for more space-efficient approaches to food production.

#### System architecture

```mermaid
flowchart LR
    A[Environmental Sensors] --> B[ESP32]
    C[Water Level Sensor] --> B
    B --> D[IoT Dashboard]
    D --> E[Monitoring]
    D --> F[AI Assistant]
    B --> G[Environmental Control]
```

#### Core systems

- Environmental monitoring
- Water-level monitoring
- Automated nutrient misting
- Sustainable CO₂ enrichment
- Cloud-based monitoring
- AI-assisted user support

#### Sustainable Development Goals

| Goal | Focus |
|:---|:---|
| SDG 02 | Zero Hunger |
| SDG 09 | Industry, Innovation and Infrastructure |
| SDG 13 | Climate Action |

</details>

<br />

### 03 / Additional Projects

<table>
<tr>
<td width="50%" valign="top">

#### Perak Smart Attendance System

<sub>DATABASE SYSTEMS / WEB DEVELOPMENT</sub>

A digital attendance management system built for the Perak Inter-School Innovation Competition.

Features participant registration, data import, search and printable reports.

`PHP` `MySQL` `XAMPP`

<sub>Solo Project · CD125 · KMPk</sub>

</td>
<td width="50%" valign="top">

#### Campus Print Shop Calculator

<sub>SOFTWARE FUNDAMENTALS / C++</sub>

A collaborative programming assignment focused on billing calculations and structured problem-solving.

My contribution was the Input–Process–Output specification.

`C++` `IPO` `Problem Solving`

[View documentation ↗](https://drive.google.com/drive/folders/1y_1XJ5LJDWUpNqsBBFU08D_w8spSWEp-)

</td>
</tr>
</table>

<br />

## `03` &nbsp; Technology Ecosystem

<p align="center">
  <img src="https://skillicons.dev/icons?i=cpp,php,mysql,git,github&theme=dark&perline=5" alt="C++, PHP, MySQL, Git and GitHub" />
</p>

<br />

| Domain | Technologies & Interests |
|:---|:---|
| **Programming** | C++ · PHP |
| **Data & Databases** | MySQL · Data Visualisation · Data Pipelines |
| **Connected Systems** | ESP32 · Environmental Sensors · IoT |
| **Development** | Git · GitHub · XAMPP · Replit |
| **Creative Tools** | Adobe Express |
| **Exploring** | Cloud Computing · Data Engineering |
| **Beyond Code** | Research · Technical Pitching · IP Management |

<br />

## `04` &nbsp; Academic Journey

### Universiti Teknologi Malaysia

`OCT 2026 — PRESENT`

**Bachelor of Computer Science (Data Engineering) with Honours**

Focusing on the foundations of computer science, data management and engineering.

<br />

### Kolej Matrikulasi Perak

`JUN 2025 — APR 2026`

**Matriculation Programme — Computer Science**

| Academic Performance | Leadership |
|:---|:---|
| **4.00 / 4.00** | PAL Leader |
| Cumulative GPA | Supremo Mathematic |

Facilitated peer-assisted learning sessions in Mathematics and STEM, helping students approach complex analytical problems.

<br />

## `05` &nbsp; Community & Affiliations

<p align="center">
  <img src="./assets/mnrb-logo.png" height="40" alt="MNRB Holdings Berhad" />
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="./assets/inotech-logo.png" height="40" alt="Inotech Studio" />
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="./assets/favoriot-logo.png" height="30" alt="FAVORIOT" />
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="./assets/persaka-logo.png" height="35" alt="PERSAKA" />
</p>

<br />

| Organisation | Capacity | Since |
|:---|:---|:---|
| [Inotech Studio](https://inotechstudio.com/) | Committee Member | Nov 2026 |
| FAVORIOT | Member | Nov 2026 |
| PERSAKA UTM | Student Member | Nov 2026 |
| MNRB Group | Scholarship Recipient | Jun 2025 |

<details>
<summary><strong>Additional organisations & programmes</strong></summary>

<br />

<p align="center">
  <img src="./assets/myso-logo.jpg" height="50" alt="MYSO" />
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="./assets/aws-academy-logo.png" height="35" alt="AWS Academy" />
  &nbsp;&nbsp;&nbsp;&nbsp;
  <img src="./assets/wysii-logo.png" height="45" alt="WYSII" />
</p>

<p align="center">
  <sub>
    Malaysia Young Scientists Organisation · AWS Academy · WYSII
  </sub>
</p>

</details>

<br />

## `06` &nbsp; GitHub Telemetry

<p align="center">
  <img
    width="49%"
    src="https://github-readme-stats.vercel.app/api?username=azridalimi&show_icons=true&hide_border=true&bg_color=0B1120&title_color=22D3EE&text_color=94A3B8&icon_color=A78BFA&ring_color=818CF8&border_radius=16"
    alt="GitHub statistics"
  />
  <img
    width="49%"
    src="https://github-readme-stats.vercel.app/api/top-langs/?username=azridalimi&layout=compact&hide_border=true&bg_color=0B1120&title_color=22D3EE&text_color=94A3B8&border_radius=16"
    alt="Most used languages"
  />
</p>

<p align="center">
  <img
    width="70%"
    src="https://streak-stats.demolab.com?user=azridalimi&hide_border=true&background=0B1120&ring=818CF8&fire=22D3EE&currStreakLabel=22D3EE&sideLabels=A78BFA&currStreakNum=F1F5F9&sideNums=F1F5F9&dates=94A3B8&stroke=334155&border_radius=16"
    alt="GitHub contribution streak"
  />
</p>

<br />

#### Contribution Activity

<p align="center">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="https://raw.githubusercontent.com/azridalimi/azridalimi/output/github-contribution-grid-snake-dark.svg"
    />
    <img
      src="https://raw.githubusercontent.com/azridalimi/azridalimi/output/github-contribution-grid-snake.svg"
      width="100%"
      alt="Animated GitHub contribution graph"
    />
  </picture>
</p>

<details>
<summary><strong>Recent development activity</strong></summary>

<br />

<!--START_SECTION:activity-->
1. Closed issue [#1](https://github.com/azridalimi/azridalimi.github.io/issues/1) in [azridalimi.github.io](https://github.com/azridalimi/azridalimi.github.io)
2. Assigned issue [#1](https://github.com/azridalimi/azridalimi.github.io/issues/1) in [azridalimi.github.io](https://github.com/azridalimi/azridalimi.github.io)
3. Opened issue [#1](https://github.com/azridalimi/azridalimi.github.io/issues/1) in [azridalimi.github.io](https://github.com/azridalimi/azridalimi.github.io)
4. Merged PR [#2](https://github.com/azridalimi/SCSE-1013/pull/2) in [SCSE-1013](https://github.com/azridalimi/SCSE-1013)
<!--END_SECTION:activity-->

<sub>Automatically generated from public GitHub activity.</sub>

</details>

<br />

## `07` &nbsp; Connect

I'm interested in conversations around data engineering, IoT, sustainable technology and collaborative STEM innovation.

<p align="center">
  <a href="https://azridalimi.github.io/"><strong>Explore my portfolio ↗</strong></a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.linkedin.com/in/muhammad-azri-224b6241a/"><strong>Connect on LinkedIn ↗</strong></a>
</p>

<br />

<p align="center">
  <img src="./assets/footer.svg" width="100%" alt="Designed around data. Driven by curiosity." />
</p>
