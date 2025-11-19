# ISA Time Machine: Backtest Your Bravery 

## Project Overview
The **ISA Time Machine** is a full-stack, client-side investment simulator designed to demystify UK Stocks & Shares ISAs and teach behavioral finance. 

Unlike generic calculators that assume a steady return, this tool fetches **real historical monthly market data (2004 - Present)**. It allows users to simulate what their recurring investments would have looked like through major global events, such as the **2008 Financial Crisis** and the **2020 COVID crash**.

> **Target Audience:** Risk-averse beginners in the UK who want to understand asset volatility and the power of compound interest before committing real funds.

---

##  Technology Stack

This project showcases proficiency across both the backend data pipeline and the frontend application interface.

### Data Engine (Backend)
* **Language:** Python (3.x)
* **Libraries:** * `yfinance`: For sourcing real stock market data.
    * `pandas`: For data cleaning, calculating monthly returns, and normalization.
* **Purpose:** The Python script runs once to extract 20+ years of high-resolution (monthly) data for multiple asset classes and outputs a clean `market_data.json` file.

### Frontend (Application)
* **Core:** Pure HTML5 and Vanilla JavaScript (ES6+)
* **Styling:** Tailwind CSS (via CDN) for a clean, modern, dark-mode 'Neobank' aesthetic.
* **Visualization:** Chart.js for rendering the interactive, high-fidelity time-series graph.

---

##  Key Features & Functionality

### 1. Hybrid Data Pipeline
The application uses a crucial hybrid approach. The primary data source is the locally generated `market_data.json` (created by Python). The JavaScript frontend dynamically loads this file, ensuring the simulation runs on real-world market volatility rather than theoretical percentages.

### 2. High-Resolution Simulation
The application simulates monthly returns (over 250 data points), making the graph jagged, erratic, and realistic—like an "earthquake monitor." This directly teaches the user about market volatility, which standard annual calculators often hide.

### 3. Investment Verdict Coach
Upon completion, a **Performance Verdict** panel analyzes the result against the initial contribution. It provides contextual feedback (e.g., *"Massive Gains, but could you have stomached the volatility?"*) rather than just a final number.

### 4. Modular Asset Selection
Users can instantly switch the simulation source using a slider to compare the long-term performance of radically different asset classes:
* 💷 **Cash (GBP):** The baseline of inflation loss.
* 📜 **US Bonds (AGG):** Low-risk, capital preservation.
* 🇬🇧 **FTSE 100 (^FTSE):** UK-centric, moderate volatility.
* 🇺🇸 **S&P 500 (^GSPC):** High-growth, benchmark for aggressive strategy.
* 🪙 **Bitcoin (BTC-USD):** Extreme volatility, high risk/reward.

---

## ⚙️ Setup and Running Locally

To run this project and generate your own market data, follow these steps:

### A. Python Setup (One-Time)

1.  **Install Python:** Ensure you have Python 3.x installed.
2.  **Install Dependencies:** Open your terminal in the project directory and run:
    ```bash
    pip install yfinance pandas
    ```
3.  **Generate Data:** Run the Python script to create the data file:
    ```bash
    python market_engine.py
    ```
    *This creates `market_data.json` (the necessary API for the frontend).*

### B. Launching the Simulator

Due to browser security restrictions (CORS), the HTML file cannot read the local JSON file when opened directly by double-clicking.

1.  **Install VS Code Extension:** Install the **"Live Server"** extension (by Ritwick Dey) in VS Code.
2.  **Go Live:** Right-click `index.html` in your file explorer and select **"Open with Live Server"**.
3.  The application will open in your browser, automatically connect to the Python data, and you can begin running simulations.

---

### Author
**Nicola Berry |Empower Digital Solutions** *Build Your Digital Authority.*
