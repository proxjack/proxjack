<p align="center">
  <img src="assets/header.svg" width="100%" alt="Jacopo Garau — Electronics Engineer" />
</p>

<table>
  <tr>
    <td><b>JG-2026</b></td>
    <td>Electronics Engineer · PCB design · Embedded</td>
    <td>Padova, IT</td>
    <td><code>REV 2026.12</code></td>
  </tr>
</table>

## 1 · Typical Applications

| Project | What it is | Stack |
|:--------|:-----------|:-----:|
| [**ToDoTree**](https://github.com/Sochi-inc/ToDoTree) | Interactive cloud-node trees for process flows and to-dos (single HTML file, offline) | HTML |
| [**BatteryPerformanceManager**](https://github.com/proxjack/BatteryPerformanceManager) | Windows tray app for Dell laptops: switch battery charge profiles and Dell Optimizer performance modes in one click | C# |
| [**Master-Thesis**](https://github.com/proxjack/Master-Thesis) | M.Sc. thesis in Electronic Engineering <!-- TODO: add the topic in a few words --> | LaTeX |
| [**Tesi_triennale**](https://github.com/proxjack/Tesi_triennale) | B.Sc. thesis in Electronic Engineering, 2023/2024 <!-- TODO: add the topic --> | LaTeX |
| [**TestBoard**](https://github.com/proxjack/TestBoard) | <!-- TODO: describe it --> Test board | HTML |

<!-- TODO: a 3D render or a photo of a board you designed makes this section stand out:
<p align="center"><img src="assets/board-render.png" width="70%" alt="PCB render" /></p>
-->

## 2 · Features

- **Hardware design**: schematic capture and PCB layout, from the first prototype to a board you can produce
- **Embedded firmware**: C/C++ on microcontrollers, serial protocols, bring-up and debugging on the bench
- **Power and batteries**: charging, battery management and power stages
- **Tooling**: small desktop and CLI tools that make the hardware easier to test and use
- Low quiescent current, high curiosity

## 3 · Description

The **JG-2026** is an electronics engineer based in Padova (B.Sc. and M.Sc. in Electronic Engineering).
It turns ideas into schematics, schematics into boards, and boards into products that actually work.
Typical use: everything between the datasheet and the oscilloscope.

<!-- TODO: add one line about your current role, e.g. "Currently: R&D hardware engineer at <company>" -->

## 4 · Pin Configuration and Functions

```
              ┌──────────╮╭──────────┐
   VCC   1 ───┤          ╰╯          ├─── 8  EN
   SDA   2 ───┤                      ├─── 7  TX
   SCL   3 ───┤       JG-2026        ├─── 6  RX
   GND   4 ───┤                      ├─── 5  NC
              └──────────────────────┘
                     DIP-8 (top view)
```

| Pin | Name | Type | Function |
|:---:|:-----|:----:|:---------|
| 1 | VCC | Power | Tea input. See *Absolute Maximum Ratings* |
| 2 | SDA | I/O | [LinkedIn](https://linkedin.com/in/jacopo-garau) |
| 3 | SCL | O | [Repositories](https://github.com/proxjack?tab=repositories) |
| 4 | GND | Power | Padova, Italy |
| 5 | NC | — | Not connected (reserved for future projects) |
| 6 | RX | I | Open an [issue](https://github.com/proxjack/proxjack/issues) to say hi <!-- TODO: or add your email here --> |
| 7 | TX | O | Shipping hardware and code, see *Typical Applications* |
| 8 | EN | I | Active high: open to collaborations on hardware projects |

## 5 · Specifications

### 5.1 Absolute Maximum Ratings

<sub>Stresses beyond these limits may cause permanent damage to the device.</sub>

| Parameter | Max | Unit |
|:----------|----:|:----:|
| Tea intake | 4 | cups/day |
| Time without an oscilloscope | 48 | h |
| Unrouted nets before tape-out | 0 | — |
| Undocumented magic numbers | 0 | — |

### 5.2 Electrical Characteristics

<sub>T<sub>A</sub> = 25 °C, typical values unless otherwise noted.</sub>

| Parameter | Test conditions | Typ |
|:----------|:----------------|:---:|
| PCB design | Altium Designer, KiCad | ▰▰▰▰▱ |
| Embedded firmware | C, C++ | ▰▰▰▰▱ |
| Circuit simulation | LTspice | ▰▰▰▱▱ |
| Desktop tools | C#, .NET | ▰▰▰▱▱ |
| Scripting and automation | Python | ▰▰▰▱▱ |
| Technical writing | LaTeX | ▰▰▰▰▱ |

<!-- TODO: check the tools and the levels; add the MCU families you use (e.g. STM32, ESP32) -->

<p>
  <img src="https://img.shields.io/badge/Altium_Designer-A5915F?style=flat-square" alt="Altium Designer" />
  <img src="https://img.shields.io/badge/KiCad-314CB0?style=flat-square&logo=kicad&logoColor=white" alt="KiCad" />
  <img src="https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black" alt="C" />
  <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/C%23_/.NET-512BD4?style=flat-square&logo=dotnet&logoColor=white" alt="C# / .NET" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/LaTeX-008080?style=flat-square&logo=latex&logoColor=white" alt="LaTeX" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" alt="Git" />
</p>

### 5.3 Typical Performance Characteristics

<p align="center">
  <img src="assets/github-performance.svg" width="100%" alt="GitHub activity: contributions per week over the last 52 weeks, with measurements (total contributions, commits, streaks) and top languages. Updated daily." />
</p>

## 6 · Revision History

| Rev | Date | Changes |
|:---:|:----:|:--------|
| C | 2026 | M.Sc. in Electronic Engineering <!-- TODO: check the year, add current role --> |
| B | 2024 | B.Sc. in Electronic Engineering |
| A | —    | First power-on: soldering iron, a breadboard and a lot of curiosity |

---

<p align="center">
  <sub>This datasheet is subject to change without notice. · <a href="https://linkedin.com/in/jacopo-garau">Contact the manufacturer</a></sub>
</p>
