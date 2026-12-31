<div align="center">

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-still.svg">
  <img src="assets/banner.svg" width="100%" alt="Pranav V. nullpointerx0: every address starts at zero.">
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/typing-still.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg">
  <img src="assets/typing-light.svg" width="100%" alt="Dereferencing null since 0x00. Detecting threats in encrypted traffic. My homelab has better uptime than my sleep. Proving access rules before they ship. Containing ransomware in Kubernetes. Currently watching: packets and donghua.">
</picture>

[![GitHub](https://img.shields.io/badge/GitHub-nullpointerx0-1b1238?style=for-the-badge&logo=github&logoColor=white&labelColor=6e4fc4)](https://github.com/nullpointerx0)
[![Email](https://img.shields.io/badge/Email-quantum.coder255%40protonmail.com-1b1238?style=for-the-badge&logo=protonmail&logoColor=white&labelColor=6e4fc4)](mailto:quantum.coder255@protonmail.com)
[![RVCE](https://img.shields.io/badge/RVCE-Bengaluru-1b1238?style=for-the-badge&logo=googlescholar&logoColor=white&labelColor=6e4fc4)](https://rvce.edu.in)

</div>

---

## About Me

I build security and systems projects, and I like the kind where being wrong is visible: a detector that reports its false alarms, a policy that has to be proved before it installs, an agent that checks a kill switch before it touches a cluster.

B.E. Computer Science and Engineering at RV College of Engineering, Bengaluru. Second year, class of 2028. Junior Hardware Lead at IEEE Tech4Good.

---

## What I Build

| Area | What I do |
|---|---|
| Network security | Encrypted-traffic analysis, malicious AI-channel detection, log pipelines |
| Verified access control | Consent rules enforced as row-level security and proved with Z3 |
| Cloud and containers | Kubernetes incident response, ransomware containment, Docker everywhere |
| Algorithms | Parallel search in C++, graph labeling, dynamic shortest paths |
| Hardware and IoT | ESP32 sensor nodes, LoRa radios, assistive devices |

---

## Projects

<table>
<tr>
<td width="50%" valign="top">

**[AnchorGate](https://github.com/nullpointerx0/AnchorGate)**: malicious AI traffic, no decryption

Classifies network sessions from packet sizes, direction and timing, on one host or as a gateway for a whole hotspot. Macro-F1 0.880 on sessions recorded after the training data, against lab-emulated attacks. Course project with teammates.

`Python` `LightGBM` `scikit-learn` `Packet capture`

</td>
<td width="50%" valign="top">

**[ADCE](https://github.com/nullpointerx0/ADCE)**: access control with a proof

Data comes back only for a purpose its owner consented to. Z3 proves every policy against a specification before it installs, and caught 20 of 20 deliberately broken ones.

`Python` `Z3` `PostgreSQL` `FastAPI`

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[KubeHeal](https://github.com/PRATHVI9607/Unisys_Model/tree/kubeheal-final)**: Kubernetes incident response

Team project that detects config drift and ransomware-like activity, then contains it. I built the Executor: the only agent allowed to make remediation changes, with a ledger and a kill switch.

`Python` `Kubernetes` `Redis` `Falco`

</td>
<td width="50%" valign="top">

**[SEATL](https://github.com/nullpointerx0/SEATL)**: graph labeling at scale

Parallel C++ solver for super edge-antimagic total labelings of complete bipartite graphs. Labels and verifies K(25,25) in 9.8 s on 8 threads. Joint research, paper in preparation.

`C++17` `OpenMP` `Tabu search`

</td>
</tr>
</table>

Also: [jute disease early warning](https://github.com/nullpointerx0/-jute-disease-forecast) (ESP32 to LSTM), [ADAPTSKEL](https://github.com/PRATHVI9607/ADAPTSKEL) (shortest paths on changing graphs, team) and [ULPF](https://github.com/Bulgy06/ULPF) (log pipeline that notices parser drift, team).

---

## Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-1b1238?style=flat-square&logo=python&logoColor=white&labelColor=6e4fc4)
![C++](https://img.shields.io/badge/C%2B%2B-1b1238?style=flat-square&logo=cplusplus&logoColor=white&labelColor=6e4fc4)
![C](https://img.shields.io/badge/C-1b1238?style=flat-square&logo=c&logoColor=white&labelColor=6e4fc4)
![SQL](https://img.shields.io/badge/SQL-1b1238?style=flat-square&logo=sqlite&logoColor=white&labelColor=6e4fc4)
![Linux](https://img.shields.io/badge/Linux-1b1238?style=flat-square&logo=linux&logoColor=white&labelColor=6e4fc4)
![Docker](https://img.shields.io/badge/Docker-1b1238?style=flat-square&logo=docker&logoColor=white&labelColor=6e4fc4)
![Kubernetes](https://img.shields.io/badge/Kubernetes-1b1238?style=flat-square&logo=kubernetes&logoColor=white&labelColor=6e4fc4)
![Redis](https://img.shields.io/badge/Redis-1b1238?style=flat-square&logo=redis&logoColor=white&labelColor=6e4fc4)
![FastAPI](https://img.shields.io/badge/FastAPI-1b1238?style=flat-square&logo=fastapi&logoColor=white&labelColor=6e4fc4)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-1b1238?style=flat-square&logo=postgresql&logoColor=white&labelColor=6e4fc4)
![PyTorch](https://img.shields.io/badge/PyTorch-1b1238?style=flat-square&logo=pytorch&logoColor=white&labelColor=6e4fc4)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1b1238?style=flat-square&logo=scikitlearn&logoColor=white&labelColor=6e4fc4)
![React](https://img.shields.io/badge/React-1b1238?style=flat-square&logo=react&logoColor=white&labelColor=6e4fc4)
![Caddy](https://img.shields.io/badge/Caddy-1b1238?style=flat-square&logo=caddy&logoColor=white&labelColor=6e4fc4)
![Wireshark](https://img.shields.io/badge/Wireshark-1b1238?style=flat-square&logo=wireshark&logoColor=white&labelColor=6e4fc4)
![Tailscale](https://img.shields.io/badge/Tailscale-1b1238?style=flat-square&logo=tailscale&logoColor=white&labelColor=6e4fc4)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-1b1238?style=flat-square&logo=raspberrypi&logoColor=white&labelColor=6e4fc4)
![ESP32](https://img.shields.io/badge/ESP32-1b1238?style=flat-square&logo=espressif&logoColor=white&labelColor=6e4fc4)
![Arduino](https://img.shields.io/badge/Arduino-1b1238?style=flat-square&logo=arduino&logoColor=white&labelColor=6e4fc4)
![Git](https://img.shields.io/badge/Git-1b1238?style=flat-square&logo=git&logoColor=white&labelColor=6e4fc4)

</div>

---

## Currently Running

```
0x00  homelab     nebula + stellar (Raspberry Pi 5), self-hosted services on Docker
0x08  hardware    EmpowerType, an audio-guided keyboard trainer for visually impaired adults
0x10  radio       two ESP32 boards talking LoRa over Meshtastic
0x18  learning    CCNA
0x20  idle        anime, donghua, manhwa
```

---

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-nullpointerx0-1b1238?style=for-the-badge&logo=github&logoColor=white&labelColor=6e4fc4)](https://github.com/nullpointerx0)
[![Email](https://img.shields.io/badge/Email-quantum.coder255%40protonmail.com-1b1238?style=for-the-badge&logo=protonmail&logoColor=white&labelColor=6e4fc4)](mailto:quantum.coder255@protonmail.com)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/footer-still.svg">
  <img src="assets/footer.svg" width="100%" alt="Process exited with code 0">
</picture>

</div>
