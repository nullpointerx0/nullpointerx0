<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/header-dark-small.svg">
  <source media="(max-width: 600px)" srcset="assets/header-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Pranav V. The handle nullpointerx0 is a pointer that moves along six memory addresses and prints the line stored at each one.">
</picture>

## About me

I'm Pranav, a second-year computer science student at RV College of Engineering, Bengaluru, graduating in 2028. I'm heading into cybersecurity, and my projects so far are on the defending side: noticing an attack, limiting the damage, and proving that a rule does what it claims.

- **I detect.** Encrypted traffic still has a shape. I train models to tell a coding agent from malware by that shape, without opening anyone's messages.
- **I contain.** When something goes wrong in a cluster, my code freezes it, isolates it and restores it. A person can stop it at any point.
- **I prove.** I'd rather check a rule than trust it, so my access policies go through a solver and my graph solver checks every answer it gives.
- **I run things.** Two machines at home, `nebula` and `stellar` (a Raspberry Pi 5), host my own services in Docker.

I put the limits of a project next to its results. If something was only tested in a lab, this page says so.

Off the clock, it's anime, donghua and manhwa. Reach me at [quantum.coder255@protonmail.com](mailto:quantum.coder255@protonmail.com).

## [AnchorGate](https://github.com/nullpointerx0/AnchorGate) catches malware hiding in AI traffic

<p>
<a href="https://github.com/nullpointerx0/AnchorGate">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/anchorgate-dark-small.svg">
  <source media="(max-width: 600px)" srcset="assets/anchorgate-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/anchorgate-dark.svg">
  <img src="assets/anchorgate-light.svg" width="100%" alt="Traffic from three programs passes a gate. OpenCode and Codex come out benign. The malware emulator, whose packets repeat at a fixed interval, is flagged as a command channel.">
</picture>
</a>
</p>

**Why it matters:** firewalls trust calls to AI services, so attackers have started sending their commands through them. Decrypting everyone's traffic to find them creates a privacy problem of its own. AnchorGate never opens it. It works from packet sizes, directions and timing, plus server names when they're visible, and names the program behind each alert.

**How well it works:** macro-F1 of 0.880 on sessions recorded after the training data, with 1 false alarm in 275 benign sessions. The attacks are lab emulators, not live malware, and the animation is a simplified picture. Built with two teammates.

`Python` `LightGBM` `scikit-learn` `packet capture`

### [ADCE](https://github.com/nullpointerx0/ADCE) makes the database refuse

<p>
<a href="https://github.com/nullpointerx0/ADCE">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/adce-dark-small.svg">
  <source media="(max-width: 600px)" srcset="assets/adce-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/adce-dark.svg">
  <img src="assets/adce-light.svg" width="100%" alt="The same query returns 57 rows when the purpose is LOAN_ASSESSMENT and 0 rows when it is CROSS_SELL.">
</picture>
</a>
</p>

**Why it matters:** consent is usually checked in application code, and one service that forgets the check leaks someone's data. ADCE moves the rule into PostgreSQL. The same query gives a loan service 57 rows and a marketing dashboard none.

**How well it works:** the Z3 solver has to prove every policy before it can be installed. It caught all 20 of the policies I broke on purpose.

`Python` `Z3` `PostgreSQL` `FastAPI`

### [KubeHeal](https://github.com/PRATHVI9607/Unisys_Model/tree/kubeheal-final) contains ransomware in a cluster

<p>
<a href="https://github.com/PRATHVI9607/Unisys_Model/tree/kubeheal-final">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/kubeheal-dark-small.svg">
  <source media="(max-width: 600px)" srcset="assets/kubeheal-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/kubeheal-dark.svg">
  <img src="assets/kubeheal-light.svg" width="100%" alt="One pod in a row starts encrypting files and turns red. It is frozen, snapshotted, quarantined, restored, rescanned and released healthy.">
</picture>
</a>
</p>

**Why it matters:** once a container starts encrypting files, every minute spent waiting for a person costs data. I built the Executor, the one agent in this team project that is allowed to make the fix. It checks a kill switch before every write.

**How well it works:** a scripted alert went through all six steps on a local cluster. Live detection still needs its own test.

`Python` `Kubernetes` `Redis` `Falco`

### [SEATL](https://github.com/nullpointerx0/SEATL) solves a puzzle too big to brute-force

<p>
<a href="https://github.com/nullpointerx0/SEATL">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/seatl-dark-small.svg">
  <source media="(max-width: 600px)" srcset="assets/seatl-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/seatl-dark.svg">
  <img src="assets/seatl-light.svg" width="100%" alt="A labeling of K(5,5) found by the solver. Edges light up in order of weight and fill every slot from 22 to 46 exactly once.">
</picture>
</a>
</p>

**Why it matters:** number every edge of a graph so that the totals run in one unbroken sequence, with no repeats and no gaps. K(25,25) has 625 edges, so trying every order is hopeless. The animation is a real K(5,5) answer from the solver.

**How well it works:** it finds and checks a K(25,25) labeling in 9.8 seconds on 8 threads. Joint research, paper in preparation.

`C++17` `OpenMP` `tabu search`

## Also

- [Jute disease early warning](https://github.com/nullpointerx0/-jute-disease-forecast) forecasts a field's weather 48 hours ahead and scores how well conditions suit two crop diseases.
- [ADAPTSKEL](https://github.com/PRATHVI9607/ADAPTSKEL) keeps shortest paths exact while the graph keeps changing. Team project.

## Skills, and where I used them

- **Network security:** packet capture, TLS metadata, traffic classification (AnchorGate)
- **Data protection:** row-level security, Z3 proofs, signed records, hash-chained audit logs (ADCE)
- **Incident response:** pod quarantine, volume snapshots, signed containment requests, kill switches (KubeHeal)
- **Machine learning:** LightGBM, scikit-learn, conformal prediction (AnchorGate), PyTorch LSTMs (jute)
- **Cloud and containers:** Kubernetes, Helm, Redis streams (KubeHeal), Docker Compose (AnchorGate, ADCE, jute), GitHub Actions (ADCE)
- **Backend and data:** FastAPI (AnchorGate, ADCE, jute), PostgreSQL and MongoDB (ADCE), MQTT and SQLite (jute)
- **Algorithms:** parallel tabu search with OpenMP (SEATL), dynamic shortest paths (ADAPTSKEL)
- **Embedded:** ESP32 firmware and ESP-NOW radio (jute)
- **Languages:** Python, C++, SQL, JavaScript

## 2026 in commits

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/year-dark-small.svg">
  <source media="(max-width: 600px)" srcset="assets/year-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/year-dark.svg">
  <img src="assets/year-light.svg" width="100%" alt="A hex dump of 2026 with one byte per day. 634 contributions on 40 days, 142 on the busiest. Commits by project: KubeHeal 300, ADCE 135, AnchorGate 44, three others 21.">
</picture>

Each byte is one day, and its value is that day's GitHub contributions in hex. The year adds up to 634, of which 415 are in private repos. The busiest day was 21 November: `8e`, or 142.

The bars count my own commits in each repo, without merges. The three others are SEATL, jute and ADAPTSKEL. The KubeHeal ones are on the team repo's `kubeheal-final` branch, which GitHub leaves out of the 634.
