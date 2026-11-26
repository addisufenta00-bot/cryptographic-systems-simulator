# 🔐 Advanced Cryptographic Systems Simulator & Performance Analyzer

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter%20Desktop-orange.svg)](https://docs.python.org/3/library/tkinter.html)
[![Security](https://img.shields.io/badge/Domain-Information%20Systems%20Security-red.svg)](https://en.wikipedia.org/wiki/Information_security)
[![Course Project](https://img.shields.io/badge/Injibara%20University-ISS%20Project%20(30%25)-green.svg)](https://www.inu.edu.et/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Academic Course:** Information System Security (ISS) — Project Weight: 30%  
> **Institution:** Injibara University, College of Engineering & Technology, Department of Information Systems  
> **Author:** Addisu (4th Year Information Systems)

---

## 📖 Executive Summary

The **Advanced Cryptographic Systems Simulator** is an interactive, zero-dependency desktop application and mathematical benchmarking suite built in Python 3.12. It provides real-time visual simulation, step-by-step mathematical dissection, and empirical performance analysis for five foundational classical ciphers:

1. **🏛️ Caesar Cipher** (Monoalphabetic Substitution)
2. **🔲 Playfair 5×5 Cipher** (Digraphic Substitution with geometric coordinate rules)
3. **🗝️ Vigenère Cipher** (Polyalphabetic Keystream Substitution)
4. **🛤️ Rail Fence Cipher** (Zig-Zag Depth Transposition)
5. **📊 Columnar Transposition Cipher** (Permutation by Keyword Sorting)

The application features a **Dynamic Multi-Criteria Comparison Engine** that executes all five algorithms on-the-fly against any arbitrary text, measuring **Live Execution Latency ($\mu s$)**, **Shannon Information Entropy ($H$)**, **Index of Coincidence ($IC$)**, and **Avalanche Displacement Ratio (%)**.

---

## 📸 Application User Interface (UI Design Showcase)

### 1. Interactive Cipher Simulator & Step-by-Step Visualizer
![Interactive Cipher Simulator](docs/screenshots/cipher_simulator.png)

*Figure 1: Dedicated left navigation rail, vertical cipher selectors, dual-mode operation banner, and character-by-character modular math breakdown.*

### 2. Dynamic Multi-Criteria Algorithm Comparison Dashboard
![Dynamic Algorithm Comparison Dashboard](docs/screenshots/algorithm_comparison.png)

*Figure 2: Real-time execution latency benchmark, Shannon Entropy meter, Index of Coincidence analysis, and live Canvas comparison bar charts.*

---

## 🚀 Key Architectural Features

### 1. 🔐 Interactive Cipher Simulator
* **Dedicated Vertical Navigation Rail:** Clean, responsive algorithm selector stacked vertically for rapid switching.
* **Dual Operation Pipeline:** Seamless `[🔒 ENCRYPT]` and `[🔓 DECRYPT]` with high-contrast operation status banners and color-coded output fields.
* **Step-by-Step Educational Visualizer:**
  * **Caesar:** Complete alphabet ruler mapping and character-by-character modular math table: `(P + k) mod 26`.
  * **Playfair:** Dynamic 5×5 matrix generation with automatic `I/J` merge, digraph pair formation, and explicit geometric transformation rules (*Same Row*, *Same Column*, *Rectangle Corner Swap*).
  * **Vigenère:** Keystream alignment, polyalphabetic modular addition/subtraction, and frequency-flattening analysis.
  * **Rail Fence:** Visual ASCII zig-zag wave rails showing bounce trajectories across rail tracks.
  * **Columnar:** Rectangular matrix write-in, keyword alphabetical ordering, and column-by-column readout sequence.

### 2. ⚖️ Dynamic Multi-Criteria Comparison Dashboard
* **Real-Time Input Analysis:** Enter any word or sentence; the engine dynamically executes all 5 ciphers and recalculates metrics in microseconds.
* **Calculated Metrics:**
  * **Latency ($\mu s$):** Empirical CPU execution speed across repeated benchmark runs with winner `⚡` badge.
  * **Buffer Efficiency:** Memory byte consumption and ciphertext-to-plaintext expansion ratios.
  * **Shannon Entropy ($H = -\sum p_i \log_2 p_i$):** Quantifies information randomness in bits per character.
  * **Index of Coincidence ($IC = \frac{\sum f_i(f_i-1)}{N(N-1)}$):** Measures immunity against statistical frequency attacks.
  * **Avalanche / Displacement %:** Quantifies percentage of characters transposed or transformed.
* **Live Graphical Canvas Meters:** Native Tkinter Canvas bar charts visualizing microsecond speed and entropy scores.
* **Bidirectional Text Sync:** Seamless text synchronization between the Simulator and the Comparison tabs.

### 3. 📊 Empirical Performance Benchmarking Suite
* Benchmarks all 5 ciphers over customizable dataset lengths (100 to 5,000 characters) and iteration counts (10 to 1,000 iterations).
* Measures separate Encryption and Decryption speeds with microsecond ($\mu s$) precision using `time.perf_counter()`.
* Generates native visual bar charts comparing execution latency without third-party plotting dependencies.
* Exports formal benchmark reports to `.txt` and `.csv` formats.

### 4. 🕵️ Automated Caesar Cryptanalysis Tool
* Automated brute-force cracker testing all 25 shift possibilities in under 1 millisecond.
* Ranks candidates using English frequency heuristics to identify the original plaintext.

---

## 📊 Comparative Analysis Matrix

| Cipher Algorithm | Cipher Classification | Key Space Size | Time Complexity | Space Complexity | Frequency Resistance | Brute-Force Resistance | Shannon Entropy Effect |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Caesar Cipher** | Monoalphabetic Sub | $25$ | $O(n)$ — Ultra Fast | $O(1)$ | ❌ Vulnerable ($IC \approx 0.067$) | ❌ Cracked in $<1$ ms | Retains Plaintext Entropy |
| **Playfair Cipher** | Digraphic Sub | $25! \approx 1.5 \times 10^{25}$ | $O(n)$ — Moderate | $O(1)$ Matrix ($5\times 5$) | ⚠️ Moderate (Hides single letters) | ⚠️ Moderate | Reduces Single-Letter Peaks |
| **Vigenère Cipher** | Polyalphabetic Sub | $26^m$ ($m = \text{key len}$) | $O(n)$ — Fast | $O(m)$ Stream | ✅ Strong (Kasiski needed) | ✅ Strong (for long keys) | **Highest Entropy ($H \uparrow$)** |
| **Rail Fence** | Transposition | $d!$ ($d = \text{rails}$) | $O(n)$ — Fast | $O(n)$ Buffer | ❌ Vulnerable (Anagram) | ⚠️ Moderate | Same Character Entropy |
| **Columnar Trans** | Permutation Grid | $k!$ ($k = \text{key len}$) | $O(n)$ — Moderate | $O(n)$ Matrix | ⚠️ Moderate (Preserves counts) | ✅ Strong (Double transposition) | High Positional Diffusion |

---

## 🛠️ Installation & Execution

### Prerequisites
* **Python 3.10+** (Tested on Python 3.12.3 on Windows 11)
* Standard library only — **Zero external dependencies required** (pure Tkinter).

### Running the Simulator
```bash
# Clone the repository
git clone https://github.com/<your-username>/cryptographic-systems-simulator.git
cd cryptographic-systems-simulator

# Run the simulator
python crypto_simulator.py
```

### Running the CLI Security Lab
```bash
python crypto_lab.py
```

---

## 📁 Repository Structure

```
cryptographic-systems-simulator/
├── crypto_simulator.py      # Main Desktop GUI application (Tkinter)
├── crypto_lab.py            # CLI Cryptographic engine (AES, RSA, Hashing)
├── README.md                # Comprehensive technical documentation
├── requirements.txt         # Project dependencies (zero-dependency core)
├── .gitignore               # Ignored files and Python cache
└── LICENSE                  # MIT Open Source License
```

---

## 🏛️ Academic Context & Credits

* **Course:** Information System Security (ISS)
* **Academic Year:** 2019 E.C. (2026/2027 G.C.)
* **College:** College of Engineering and Technology
* **Department:** Department of Information Systems
* **University:** Injibara University, Ethiopia
* **Author:** Addisu

---

## 📄 License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
