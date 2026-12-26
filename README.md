# Stable Landau-Lifshitz Kinetic Integration — 383 ns Window

This component implements a highly stable algorithmic solver for the long-term temporal evolution of ultra-relativistic electrons within an Ultra-High Vacuum (UHV) environment. It specializes in preventing numerical divergence across macroscopic timescales, specifically modeling a **383-nanosecond kinetic window** bound by plasma front impacts and nozzle erosion limits.

## 📊 Visual Output

The script generates a real-time diagnostic plot designed to monitor multi-nanosecond energy trajectories while optimization filters keep system memory footprint low:
* **Stable Energy Trajectory ($\gamma$):** A high-contrast continuous profile mapping the long-term dampening behavior of the Lorentz factor ($\gamma$) against the interaction timeline.
* **Critical Temporal Threshold:** A distinct vertical reference boundary ($t = 383\text{ ns}$) marking the physical intersection point of the plasma impact front.

## 🛠️Technical Details & Specifications

* **Mathematical Foundations:** Resolves the dynamic equilibrium between continuous electrostatic pulling forces and non-linear Landau-Lifshitz braking fractions over macro-windows. It leverages sub-sampling diagnostics to log every 1000th step, avoiding memory saturation during heavy compute loops.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Employs an ultra-fine localized internal step architecture ($dt \approx 0.38\text{ ps}$ across $1,000,000$ iterations) to sustain rigorous convergence and mathematical stability against step-size variations.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
 ```bash
 pip install numpy matplotlib
 ```

2. Run the computational script:
 ```bash
 python landau_stable_trajectory_383ns.py
 ``` 

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
