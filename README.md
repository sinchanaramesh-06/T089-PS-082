# T089-PS-082

# Renewable Energy Certificate and Carbon Credit Trading Ledger

**Problem Statement:** PS-082  
**Domain:** Energy and Carbon Markets  
**Technology:** Python 3.10+

## Project Overview

This project implements a registry and settlement engine for Renewable Energy Certificates (RECs) and Carbon Credits. It supports generator registration, certificate issuance, double-auction trading, financial settlement, certificate transfers, and Renewable Purchase Obligation (RPO) compliance.

## Demo Video 
https://drive.google.com/file/d/1grEussP780dVUx6D3bb-Fqs2f1jntZKA/view?usp=sharing

## How to Run the Project

### 1. Prerequisites
- Python 3.10 or later
- Git (if cloning the repository)

### 2. Install Dependencies

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Run the Application

From the project root directory:

```bash
python -m carbon_exchange.cli --data data --output output
```

### 4. Run Automated Tests

```bash
python run_all_tests.py
```

Alternatively:

```bash
python -m pytest -v
```

## Generated Output Files

The application generates six CSV reports:

1. `issuance_results.csv` – Certificate issuance application results.
2. `session_results.csv` – Individual trading order results, fees, and cash movements.
3. `session_summary.csv` – Summary of each trading session and clearing prices.
4. `registry_balances.csv` – Certificate holdings by member, category, and vintage.
5. `compliance_report.csv` – RPO targets, retirements, shortfalls, carry-forward, and penalties.
6. `member_accounts.csv` – Member funds, blocked margins, and reversal liabilities.

## Project Documentation

- `BR_TRACEABILITY.md` – Business rule traceability.
- `WEEK3_SOFTWARE_DESIGN_DOCUMENT.md` – Software design and architecture.
- `OUTPUTS_SUMMARY.md` – Summary of generated output files.
