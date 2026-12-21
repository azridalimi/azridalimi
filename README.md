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

<!-- ═══════════ 02 SELECTED WORK ═══════════ -->

<p align="center">
  <img
    src="./assets/section-projects.svg"
    width="100%"
    alt="02 — Selected Work"
  />
</p>

A selection of projects exploring **data engineering, connected hardware and sustainable technology**.

<!-- ────────── PROJECT 001 / HAZESHIELD ────────── -->

<p align="center">
  <a href="https://azridalimi.github.io/hazeshield-website/">
    <img
      src="./assets/hazeshield-banner.svg"
      width="100%"
      alt="HazeShield Indoor Farm — Team Verdanex, Global Sustainability Challenge 2026"
    />
  </a>
</p>

### HazeShield Indoor Farm

**Can intelligent air filtration protect indoor crops from transboundary haze?**

Developed as a project concept by **Team Verdanex** for the **Global Sustainability Challenge 2026**, HazeShield combines environmental sensing, automated air filtration and data logging to investigate the relationship between air quality, plant growth and energy consumption.

<p align="center">
  <a href="https://azridalimi.github.io/hazeshield-website/">
    <img
      src="./assets/hazeshield-prototype.png"
      width="75%"
      alt="HazeShield Indoor Farm prototype"
    />
  </a>
  <br />
  <sub>FIG. 01 — HAZESHIELD INDOOR FARM PROTOTYPE</sub>
</p>

<p align="center">
  <img
    src="./assets/hazeshield-metrics.svg"
    width="100%"
    alt="ESP32-S3 controller · PM2.5 monitoring · Estimated component cost RM435"
  />
</p>

<p align="center">
  <a href="https://azridalimi.github.io/hazeshield-website/">
    <img
      src="./assets/explore-project.svg"
      width="240"
      alt="Explore HazeShield Project"
    />
  </a>
</p>

<details>
<summary><strong>01 &nbsp; / &nbsp; Problem Statement</strong></summary>

<br />

Transboundary haze reduces the sunlight available for photosynthesis and introduces fine particulate matter into growing environments.

HazeShield investigates whether sensor-driven air filtration can improve indoor growing conditions while managing energy consumption.

</details>

<details>
<summary><strong>02 &nbsp; / &nbsp; System Architecture</strong></summary>

<br />

The ESP32-S3 acts as the central processing unit, collecting environmental readings and controlling airflow according to measured air quality.

```mermaid
flowchart LR

    A["PM2.5 Sensor"]
    B["Temperature & Humidity"]
    C{{"ESP32-S3"}}
    D["Fan Controller"]
    E["HEPA Filtration"]
    F["Live Display"]
    G[("Data Logging")]

    A --> C
    B --> C
    C --> D
    D --> E
    C --> F
    C --> G

    classDef sensor fill:#102A36,stroke:#22D3EE,stroke-width:2px,color:#E2E8F0
    classDef core fill:#1E1B4B,stroke:#A78BFA,stroke-width:2px,color:#F1F5F9
    classDef output fill:#102A28,stroke:#2DD4BF,stroke-width:2px,color:#E2E8F0
    classDef storage fill:#172554,stroke:#60A5FA,stroke-width:2px,color:#E2E8F0

    class A,B sensor
    class C core
    class D,E,F output
    class G storage

    linkStyle default stroke:#60A5FA,stroke-width:2px
```

</details>

<details>
<summary><strong>03 &nbsp; / &nbsp; Hardware Configuration</strong></summary>

<br />

| Component | Function |
|:---|:---|
| `ESP32-S3` | Central processing and automation |
| `PMS5003` | PM2.5 particulate monitoring |
| `DHT22` | Temperature and humidity |
| `12V 80mm Fan` | Controlled airflow |
| `HEPA Filter` | Particle filtration |
| `Live Display` | Environmental readings |

**Form factor:** Ø100 mm × 200 mm

**Estimated component cost:** RM435

</details>

<details>
<summary><strong>04 &nbsp; / &nbsp; Experimental Design</strong></summary>

<br />

The proposed evaluation compares three growing environments using a leafy crop such as lettuce.

| Configuration | Filtration | Control |
|:---|:---|:---|
| Control | None | None |
| Manual | HEPA | Fixed-speed fan |
| Automated | HEPA | Sensor-triggered fan |

#### Evaluation metrics

- PM2.5 concentration
- Energy consumption
- Temperature and humidity
- Plant height
- Leaf count

The objective is to evaluate whether automated filtration provides measurable benefits relative to its energy and component costs.

</details>

<details>
<summary><strong>05 &nbsp; / &nbsp; Team & Programme</strong></summary>

<br />

<p align="center">
  <img
    src="./assets/verdanex-logo.png"
    width="180"
    alt="Team Verdanex"
  />
</p>

<p align="center">
  <strong>VERDANEX</strong>
  <br />
  <em>Innovating Today, Greening Tomorrow.</em>
</p>

| | |
|:---|:---|
| Programme | Global Sustainability Challenge 2026 |
| Institution | Universiti Teknologi Malaysia |
| Domain | Green Technology Innovation |
| Focus | Smart Agriculture & Environmental Monitoring |

</details>

<br />

<p align="center">
  <img
    src="./assets/aerovision-banner.svg"
    width="100%"
    alt="AeroVision — Intelligent Vertical Agriculture, Team INOTECH, PPIPK 2025"
  />
</p>

### AeroVision — AV-INOFARMING

**Can vertical aeroponic systems and sustainable CO₂ enrichment accelerate plant growth?**

As a co-creator of AeroVision, I worked with **Team INOTECH** on an AI-integrated farming system that combines environmental sensing, nutrient misting, cloud monitoring and sustainable CO₂ enrichment.

<p align="center">
  <img
    src="./assets/aerovision-metrics.svg"
    width="100%"
    alt="Role: Co-Creator · Platform: ESP32 · Domain: AgriTech"
  />
</p>

<table width="100%">
  <tr>
    <td width="50%" align="center">

<img src="./assets/prototype.svg" width="80%" alt="Physical Prototype" />

<img src="./assets/av-inofarming-prototype.jpg" width="100%" alt="AeroVision physical prototype" />

<sub>FIG. 02 — AEROVISION PHYSICAL PROTOTYPE</sub>

</td>
<td width="50%" align="center">

<img src="./assets/design.svg" width="80%" alt="Engineering Design" />

<img src="./assets/av-inofarming-design.jpg" width="100%" alt="AeroVision SketchUp design" />

<sub>FIG. 03 — ENGINEERING DESIGN & SYSTEM LAYOUT</sub>

</td>
  </tr>
</table>

<details>
<summary><strong>01 &nbsp; / &nbsp; Problem Statement</strong></summary>

<br />

Limited agricultural land and resource constraints create a need for more space-efficient approaches to food production.

AeroVision investigates whether vertical aeroponics and controlled environmental enrichment can improve growing efficiency compared to traditional soil-based farming.

</details>

<details>
<summary><strong>02 &nbsp; / &nbsp; System Architecture</strong></summary>

<br />

The ESP32 acts as the central controller, managing environmental inputs and delivering automated environmental adjustments through the monitoring system.

```mermaid
flowchart LR

    A["Environmental Sensors"]
    B["Water Level Sensor"]
    C{{"ESP32"}}
    D["Nutrient Misting"]
    E["Environmental Control"]
    F["IoT Dashboard"]
    G["Cloud Storage"]
    H["AI Assistant"]

    A --> C
    B --> C
    C --> D
    C --> E
    C --> F
    F --> G
    F --> H

    classDef sensor fill:#102A36,stroke:#2DD4BF,stroke-width:2px,color:#E2E8F0
    classDef core fill:#1E1B4B,stroke:#A78BFA,stroke-width:2px,color:#F1F5F9
    classDef output fill:#102A28,stroke:#34D399,stroke-width:2px,color:#E2E8F0
    classDef cloud fill:#172554,stroke:#60A5FA,stroke-width:2px,color:#E2E8F0

    class A,B sensor
    class C core
    class D,E output
    class F,G,H cloud

    linkStyle default stroke:#5EEAD4,stroke-width:2px
```

</details>

<details>
<summary><strong>03 &nbsp; / &nbsp; Hardware & Core Systems</strong></summary>

<br />

#### Hardware

| Component | Function |
|:---|:---|
| `ESP32` | Central processing |
| `SCD40` | CO₂, temperature and humidity |
| `Ultrasonic Sensor` | Water level monitoring |
| `Mist Nozzles` | Nutrient delivery |
| `UV LEDs` | Lighting support |
| `CO₂ Feeder` | Environmental enrichment |

#### Core systems

- Environmental monitoring
- Water-level monitoring
- Automated nutrient misting
- Sustainable CO₂ enrichment
- Cloud-based monitoring
- AI-assisted support

</details>

<details>
<summary><strong>04 &nbsp; / &nbsp; Sustainability</strong></summary>

<br />

AeroVision explores more resource-efficient approaches to agriculture through vertical space optimisation and precise resource delivery.

#### Sustainable Development Goals

| Goal | Focus |
|:---|:---|
| SDG 02 | Zero Hunger |
| SDG 09 | Industry, Innovation and Infrastructure |
| SDG 13 | Climate Action |

</details>

<details>
<summary><strong>05 &nbsp; / &nbsp; Team & Programme</strong></summary>

<br />

| | |
|:---|:---|
| Team | INOTECH |
| Programme | PPIPK 2025 |
| Category | Physical Product / Digital Integration |
| Focus | Smart Agriculture & Sustainable Systems |

</details>

<br />
<!-- ═══════════ SOFTWARE ARCHIVE ═══════════ -->

<p align="center">
  <img
    src="./assets/software-archive.svg"
    width="100%"
    alt="Additional Projects — Software Archive"
  />
</p>

<!-- ────────── PROJECT CARDS ────────── -->

<p align="center">
  <a href="#perak-smart-attendance"><img src="./assets/psas-card.svg" width="49%" alt="Perak Smart Attendance System — PHP, MySQL and XAMPP" /></a>
  <a href="https://drive.google.com/drive/folders/1y_1XJ5LJDWUpNqsBBFU08D_w8spSWEp-"><img src="./assets/calculator-card.svg" width="49%" alt="Campus Print Shop Bill Calculator — C++ Group Project" /></a>
</p>

<!-- ────────── PROJECT 003 / PSAS ────────── -->

<a name="perak-smart-attendance"></a>

<details>
<summary><strong>03 &nbsp; / &nbsp; Perak Smart Attendance System</strong></summary>

<br />

**A digital approach to attendance management.**

Developed as a solo database project at **Kolej Matrikulasi Perak**, PSAS replaces paper-based attendance records with a centralised web application for the Perak Inter-School Innovation Competition.

#### System Overview

```mermaid
flowchart LR

    A["Web Interface"]
    B{{"PHP Application"}}
    C[("MySQL Database")]
    D["Participant Search"]
    E["Attendance Records"]
    F["Printable Reports"]

    A --> B
    B <--> C
    B --> D
    B --> E
    B --> F

    classDef interface fill:#102A36,stroke:#22D3EE,stroke-width:2px,color:#E2E8F0
    classDef core fill:#1E1B4B,stroke:#A78BFA,stroke-width:2px,color:#F1F5F9
    classDef storage fill:#241942,stroke:#C4B5FD,stroke-width:2px,color:#E2E8F0
    classDef output fill:#172554,stroke:#60A5FA,stroke-width:2px,color:#E2E8F0

    class A interface
    class B core
    class C storage
    class D,E,F output

    linkStyle default stroke:#A78BFA,stroke-width:2px
```

#### Core Features

- User registration and login
- Participant data import
- Participant search
- Digital attendance management
- Printable attendance reports
- Attendance statistics and participant breakdowns

#### Technical Stack

| Component | Technology |
|:---|:---|
| Application | PHP |
| Database | MySQL |
| Development Environment | XAMPP |
| Methodology | Iterative SDLC |

#### Project Information

| | |
|:---|:---|
| Project Type | Individual Assignment |
| Institution | Kolej Matrikulasi Perak |
| Course | Database 2 |
| Course Code | CD125 |
| Domain | Database Systems & Web Development |

</details>

<!-- ────────── PROJECT 004 / CALCULATOR ────────── -->

<details>
<summary><strong>04 &nbsp; / &nbsp; Campus Print Shop Bill Calculator</strong></summary>

<br />

**Translating everyday billing requirements into structured computational logic.**

A collaborative programming assignment developed with **Kumpulun Enterprise** for the Fundamental Programming Concepts course at Universiti Teknologi Malaysia.

#### Computational Model

```mermaid
flowchart LR

    A["Input"]
    B{{"Process"}}
    C["Output"]

    A --> B
    B --> C

    classDef input fill:#102A36,stroke:#22D3EE,stroke-width:2px,color:#E2E8F0
    classDef process fill:#1E1B4B,stroke:#A78BFA,stroke-width:2px,color:#F1F5F9
    classDef output fill:#102A28,stroke:#2DD4BF,stroke-width:2px,color:#E2E8F0

    class A input
    class B process
    class C output

    linkStyle default stroke:#60A5FA,stroke-width:2px
```

#### My Contribution

I was responsible for developing the **Input–Process–Output (IPO) table**, identifying the required inputs, processing logic and expected outputs.

My teammates contributed the pseudocode and flowchart.

#### Project Information

| | |
|:---|:---|
| Project Type | Group Assignment |
| Team | Kumpulun Enterprise |
| Institution | Universiti Teknologi Malaysia |
| Course | Fundamental Programming Concepts |
| Course Code | SCSE1013 |
| Language | C++ |
| Contribution | IPO Specification |

**[View Project Documentation ↗](https://drive.google.com/drive/folders/1y_1XJ5LJDWUpNqsBBFU08D_w8spSWEp-)**

</details>

<br />

<!-- ═══════════ 03 TECHNOLOGY ECOSYSTEM ═══════════ -->

<p align="center">
  <img
    src="./assets/section-technology.svg"
    width="100%"
    alt="03 — Technology Ecosystem"
  />
</p>

My technical interests span **software development, database systems and connected hardware**, with a growing focus on cloud-based data engineering.

<!-- ────────── TECHNOLOGY NETWORK ────────── -->

<p align="center">
  <img
    src="./assets/technology-network.svg"
    width="100%"
    alt="AZR Technology Network — C++, PHP, MySQL, ESP32, Git and GitHub"
  />
</p>

<!-- ────────── TECHNOLOGY DASHBOARD ────────── -->

<p align="center">
  <img
    src="./assets/technology-dashboard.svg"
    width="100%"
    alt="Development: C++, PHP, Git and GitHub. Data Systems: MySQL and Visualisation. Connected Systems: ESP32 and IoT. Exploring: Cloud Computing and Data Pipelines."
  />
</p>

<!-- ────────── TECHNICAL DETAILS ────────── -->

<details>
<summary><strong>01 &nbsp; / &nbsp; Languages & Technologies</strong></summary>

<br />

| Technology | Application |
|:---|:---|
| `C++` | Programming fundamentals and computational logic |
| `PHP` | Server-side web development |
| `MySQL` | Relational database management |
| `ESP32` | Embedded systems and IoT applications |
| `Git` | Version control |
| `GitHub` | Repository management and collaboration |

</details>

<details>
<summary><strong>02 &nbsp; / &nbsp; Development Environment</strong></summary>

<br />

| Tool | Purpose |
|:---|:---|
| XAMPP | Local web development |
| GitHub Copilot | AI-assisted development |
| Replit | Online development environment |
| Adobe Express | Visual communication and creative design |

</details>

<details>
<summary><strong>03 &nbsp; / &nbsp; Beyond Code</strong></summary>

<br />

My experience extends beyond programming into applied research, technical communication and STEM innovation.

- Research and development
- Technical presentation and pitching
- Smart agriculture innovation
- Problem-solving and analytical thinking
- Intellectual property and copyright management
- Peer-assisted learning
- Collaborative project development

</details>

<details>
<summary><strong>04 &nbsp; / &nbsp; Current Learning Focus</strong></summary>

<br />

I'm developing my foundations in data engineering, with a particular interest in how data travels from physical devices to analytical systems.

| Area | Learning Interest |
|:---|:---|
| Data Engineering | Data collection, transformation and integration |
| Cloud Computing | Cloud-based storage and processing |
| Data Visualisation | Turning raw information into meaningful insights |
| Internet of Things | Connected devices and environmental monitoring |
| Data Pipelines | Automated data movement and processing |

My long-term goal is to connect the physical and digital worlds through reliable, scalable data systems.

</details>

<br />
<!-- ═══════════ 04 ACADEMIC JOURNEY ═══════════ -->

<p align="center">
  <img
    src="./assets/section-education.svg"
    width="100%"
    alt="04 — Education and Academic Journey"
  />
</p>

My academic journey combines **computer science, peer leadership and STEM innovation**, building the foundations for a career in data engineering.

<!-- ────────── ACADEMIC TIMELINE ────────── -->

<p align="center">
  <img
    src="./assets/academic-timeline.svg"
    width="100%"
    alt="Universiti Teknologi Malaysia — Data Engineering. Kolej Matrikulasi Perak — CGPA 4.00 and PAL Leader. MNRB Scholarship Fund recipient since June 2025."
  />
</p>

<!-- ────────── ACADEMIC DETAILS ────────── -->

<details>
<summary><strong>01 &nbsp; / &nbsp; Universiti Teknologi Malaysia</strong></summary>

<br />

**Bachelor of Computer Science (Data Engineering) with Honours**

`OCT 2026 — PRESENT`

My undergraduate studies focus on building a strong foundation in computer science, database management and data engineering.

#### Academic Interests

- Data engineering and integration
- Database management systems
- Programming and computational thinking
- Cloud computing
- Data visualisation
- Internet of Things

</details>

<details>
<summary><strong>02 &nbsp; / &nbsp; Kolej Matrikulasi Perak</strong></summary>

<br />

**Matriculation Programme — Computer Science**

`JUN 2025 — APR 2026`

| Academic Record | Details |
|:---|:---|
| Institution | Kolej Matrikulasi Perak |
| Programme | Computer Science |
| CGPA | **4.00 / 4.00** |
| Leadership | PAL Leader |
| Programme Role | Supremo Mathematic |

#### Peer-Assisted Learning

As a **PAL Leader**, I facilitated peer-to-peer learning sessions in Mathematics and STEM subjects.

I helped classmates break down complex analytical problems into manageable steps while developing my own communication, leadership and problem-solving skills.

</details>

<details>
<summary><strong>03 &nbsp; / &nbsp; Scholarship & Recognition</strong></summary>

<br />

<p align="center">
  <img
    src="./assets/mnrb-logo.png"
    height="65"
    alt="MNRB Holdings Berhad"
  />
</p>

<p align="center">
  <strong>MNRB Scholarship Fund</strong>
  <br />
  <sub>MNRB HOLDINGS BERHAD</sub>
</p>

I am a recipient of the **MNRB Scholarship Fund**, supporting my academic journey in computer science and data engineering.

| | |
|:---|:---|
| Recognition | MNRB Scholarship Fund |
| Organisation | MNRB Holdings Berhad |
| Recipient Since | June 2025 |
| Field of Study | Computer Science |

</details>

<br />

<!-- ═══════════ 05 COMMUNITY & AFFILIATIONS ═══════════ -->

<p align="center">
  <img
    src="./assets/section-community.svg"
    width="100%"
    alt="05 — Community and Affiliations"
  />
</p>

Beyond academics, I enjoy being part of communities that bring together **technology, innovation, leadership and collaborative learning**.

<!-- ────────── CONSTELLATION NETWORK ────────── -->

<p align="center">
  <img
    src="./assets/community-network.svg"
    width="100%"
    alt="Community Network — Inotech Studio, FAVORIOT, PERSAKA and MNRB"
  />
</p>

<!-- ────────── ORGANISATION CARDS ────────── -->

<table>
  <tr>
    <td width="50%" align="center" valign="top">

<br />

<a href="https://inotechstudio.com/">
  <img
    src="./assets/inotech-logo.png"
    height="65"
    alt="Inotech Studio"
  />
</a>

<h3>Inotech Studio</h3>

<sub>MAKER COMMUNITY</sub>

<br /><br />

<strong>Committee Member</strong>

<p>
A Malaysian maker community focused on 3D printing, microcontrollers, sensors and hands-on innovation.
</p>

<sub>NOV 2026 · REMOTE</sub>

<br /><br />

<a href="https://inotechstudio.com/">
  <strong>Explore Inotech ↗</strong>
</a>

<br /><br />

</td>

<td width="50%" align="center" valign="top">

<br />

<img
  src="./assets/favoriot-logo.png"
  height="65"
  alt="FAVORIOT"
/>

<h3>FAVORIOT</h3>

<sub>INTERNET OF THINGS</sub>

<br /><br />

<strong>Member</strong>

<p>
Exploring the Internet of Things ecosystem, connected devices and the relationship between hardware and data.
</p>

<sub>NOV 2026 · MALAYSIA</sub>

<br /><br />

</td>
  </tr>

  <tr>
    <td width="50%" align="center" valign="top">

<br />

<img
  src="./assets/persaka-logo.png"
  height="65"
  alt="PERSAKA UTM"
/>

<h3>PERSAKA</h3>

<sub>COMPUTER SCIENCE COMMUNITY</sub>

<br /><br />

<strong>Student Member</strong>

<p>
Persatuan Mahasiswa Sains Komputer, Universiti Teknologi Malaysia. A community connecting computer science students through academic and professional development.
</p>

<sub>NOV 2026 · UTM</sub>

<br /><br />

</td>

<td width="50%" align="center" valign="top">

<br />

<img
  src="./assets/mnrb-logo.png"
  height="65"
  alt="MNRB Holdings Berhad"
/>

<h3>MNRB Group</h3>

<sub>ACADEMIC RECOGNITION</sub>

<br /><br />

<strong>Scholarship Recipient</strong>

<p>
Recipient of the MNRB Scholarship Fund, supporting my academic journey in Computer Science and Data Engineering.
</p>

<sub>JUN 2025 · MALAYSIA</sub>

<br /><br />

</td>
  </tr>
</table>

<!-- ────────── ADDITIONAL PROGRAMMES ────────── -->

<p align="center">
  <img
    src="./assets/community-programmes.svg"
    width="100%"
    alt="Additional Organisations and Programmes"
  />
</p>

<p align="center">
  <img
    src="./assets/myso-logo.jpg"
    height="65"
    alt="Malaysia Young Scientists Organisation"
  />
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <img
    src="./assets/aws-academy-logo.png"
    height="55"
    alt="AWS Academy"
  />
  &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
  <img
    src="./assets/wysii-logo.png"
    height="65"
    alt="World Youth STEM Invention Innovation"
  />
</p>

<p align="center">
  <sub>
    MYSO &nbsp; / &nbsp; AWS ACADEMY &nbsp; / &nbsp; WYSII
  </sub>
</p>

<details>
<summary><strong>Community &amp; Involvement Overview</strong></summary>

<br />

| Organisation | Capacity | Since |
|:---|:---|:---|
| [Inotech Studio](https://inotechstudio.com/) | Committee Member | Nov 2026 |
| FAVORIOT | Member | Nov 2026 |
| PERSAKA UTM | Student Member | Nov 2026 |
| MNRB Group | Scholarship Recipient | Jun 2025 |

#### Areas of Interest

- Maker culture and technical innovation
- STEM outreach and collaborative learning
- Internet of Things
- Leadership and community development
- Industry engagement

</details>

<br />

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

<!-- ═══════════ 06 GITHUB TELEMETRY ═══════════ -->

<p align="center">
  <img
    src="./assets/section-telemetry.svg"
    width="100%"
    alt="06 — GitHub Telemetry"
  />
</p>

An automated overview of my development activity, generated using **Python, GitHub API and GitHub Actions**.

<!-- ────────── DEVELOPER OVERVIEW ────────── -->

<p align="center">
  <img
    src="./assets/telemetry.svg"
    width="100%"
    alt="GitHub developer overview and 30-day contribution activity"
  />
</p>

<!-- ────────── ANALYTICS DASHBOARD ────────── -->

<p align="center">
  <img
    src="./assets/languages.svg"
    width="49%"
    alt="Programming language distribution by code size"
  />
  <img
    src="./assets/streak.svg"
    width="49%"
    alt="Contribution streak and active days over the last 365 days"
  />
</p>

<!-- ────────── CONTRIBUTION MATRIX ────────── -->

<p align="center">
  <sub>━━━━━━━━━━ &nbsp; CONTRIBUTION MATRIX &nbsp; ━━━━━━━━━━</sub>
</p>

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

<!-- ────────── AUTOMATED ACTIVITY LOG ────────── -->

<details>
<summary><strong>01 &nbsp; / &nbsp; Recent Development Activity</strong></summary>

<br />

<!--START_SECTION:activity-->
1. 🔒 Closed issue [#1](https://github.com/azridalimi/azridalimi.github.io/issues/1) in [azridalimi/azridalimi.github.io](https://github.com/azridalimi/azridalimi.github.io)
2. ℹ️ Assigned issue [#1](https://github.com/azridalimi/azridalimi.github.io/issues/1) in [azridalimi/azridalimi.github.io](https://github.com/azridalimi/azridalimi.github.io)
3. ❗ Opened issue [#1](https://github.com/azridalimi/azridalimi.github.io/issues/1) in [azridalimi/azridalimi.github.io](https://github.com/azridalimi/azridalimi.github.io)
4. 🎉 Merged PR [#2](https://github.com/azridalimi/SCSE-1013/pull/2) in [azridalimi/SCSE-1013](https://github.com/azridalimi/SCSE-1013)
5. 💪 Opened PR [#2](https://github.com/azridalimi/SCSE-1013/pull/2) in [azridalimi/SCSE-1013](https://github.com/azridalimi/SCSE-1013)
6. 🎉 Merged PR [#1](https://github.com/azridalimi/SCSE-1013/pull/1) in [azridalimi/SCSE-1013](https://github.com/azridalimi/SCSE-1013)
7. 💪 Opened PR [#1](https://github.com/azridalimi/SCSE-1013/pull/1) in [azridalimi/SCSE-1013](https://github.com/azridalimi/SCSE-1013)
<!--END_SECTION:activity-->

<sub>Automatically generated from public GitHub activity.</sub>

</details>

<!-- ────────── DATA PIPELINE ────────── -->

<details>
<summary><strong>02 &nbsp; / &nbsp; Behind the Dashboard</strong></summary>

<br />

This dashboard is generated through a scheduled data pipeline built directly into my GitHub profile repository.

#### Pipeline Architecture

| Stage | Technology | Function |
|:---|:---|:---|
| Extract | GitHub REST API | Retrieve public profile metrics |
| Extract | GitHub GraphQL API | Retrieve contributions and repository data |
| Transform | Python | Aggregate and calculate statistics |
| Visualise | SVG | Generate custom analytics dashboards |
| Automate | GitHub Actions | Schedule updates and publish assets |

#### Data Sources

- Public repository count
- Stars across owned public non-fork repositories
- GitHub contribution calendar
- Programming language distribution by code size
- Contribution streaks within a rolling 365-day window

The language chart represents code distribution, not proficiency.

#### Implementation

- [Python Analytics Engine](./scripts/generate_telemetry.py)
- [Automation Workflow](./.github/workflows/telemetry.yml)
- [Workflow Runs](https://github.com/azridalimi/azridalimi/actions/workflows/telemetry.yml)

</details>

<p align="center">
  <sub>
    PYTHON &nbsp; / &nbsp; GITHUB API &nbsp; / &nbsp; GITHUB ACTIONS
  </sub>
  <br />
  <sub>Scheduled refresh every six hours</sub>
</p>

<br />

<!-- ========================================================= -->
<!-- 07 / CONNECT                                              -->
<!-- ========================================================= -->

<br />

<p align="center">
  <img src="./assets/section-connect.svg" width="100%" alt="07 — Connect" />
</p>

<p align="center">
  <img src="./assets/connect-interface.svg" width="100%" alt="Let's build something. Data, technology and innovation." />
</p>

<p align="center">
  I'm always open to meaningful conversations around
  <strong>data engineering</strong>,
  <strong>IoT</strong>,
  <strong>sustainable technology</strong>
  and collaborative STEM innovation.
</p>

<p align="center">
  Whether it's exchanging ideas, exploring a project or building something together,
  I'd love to connect.
</p>

<p align="center">
  <a href="https://azridalimi.github.io/"><img src="./assets/connect-portfolio.svg" width="49%" alt="Explore my portfolio" /></a>
  <a href="https://www.linkedin.com/in/muhammad-azri-224b6241a/"><img src="./assets/connect-linkedin.svg" width="49%" alt="Connect with Muhammad Azri on LinkedIn" /></a>
</p>

<!-- ========================================================= -->
<!-- NEXUS / SIGNATURE                                         -->
<!-- ========================================================= -->

<br />

<p align="center">
  <img src="./assets/nexus-footer.svg" width="100%" alt="Muhammad Azri — From sensors to systems. From data to impact." />
</p>
