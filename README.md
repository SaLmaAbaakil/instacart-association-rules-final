# Association Rules Mining at Large Scale: Instacart Market Basket Analysis

Data Mining project, Master Data Engineering and Artificial Intelligence,
École Nationale Supérieure de l'Intelligence Artificielle et Sciences des Données (Taroudant).

Author: Salma Abaakil · Supervisor: Adil Baqach

## 1. Project overview

This project mines association rules from the Instacart Market Basket Analysis
dataset (Kaggle) and studies how the results change with the level of
granularity and with the algorithm used. The work follows the CRISP-DM methodology.

### Research questions

1. How does the granularity level (department, aisle, product) change the discovered rules?
2. How do Apriori and FP-Growth behave (run time and memory) when the minimum support decreases?
3. Are rules with high lift but very low support useful, or simply noise?
4. Which products are most often added first to a basket, and which rules follow them?

## 2. Dataset

Source: https://www.kaggle.com/c/instacart-market-basket-analysis

| File | Description |
|---|---|
| `orders.csv` | One row per order |
| `order_products__prior.csv` | Products in prior orders (main transaction source) |
| `order_products__train.csv` | Products in training orders |
| `products.csv` | Product catalogue with aisle and department ids |
| `aisles.csv` | Aisle labels |
| `departments.csv` | Department labels |

The raw files are **not** included in this repository (size and licence).
Download them from Kaggle and place them in `data/raw/`.

## 3. Repository structure

```
instacart-association-rules/
├── data/
│   ├── raw/             # original Kaggle CSV files (not versioned)
│   └── processed/       # generated files (not versioned)
├── notebooks/
│   ├── 01_Data_Understanding.ipynb
│   ├── 02_Data_Preparation.ipynb
│   ├── 03_Association_Rule_Mining.ipynb
│   ├── 04_Apriori_vs_FPGrowth.ipynb
│   ├── 05_High_Lift_Low_Support_Analysis.ipynb
│   └── 06_First_Added_Products_Analysis.ipynb
├── src/
│   ├── config.py        # paths, random seed, support thresholds
│   └── benchmark.py     # run time and memory measurement
├── results/             # benchmark tables and other outputs (generated)
├── figures/             # figures used in the report
├── report/              # CRISP-DM report (PDF and LaTeX source)
├── requirements.txt
└── README.md
```

## 4. Notebooks

| Notebook | Content | CRISP-DM phase |
|---|---|---|
| 01 | Dataset structure, missing values, distributions | Data Understanding |
| 02 | Transaction construction, sampling | Data Preparation |
| 03 | Rules at department, aisle and product level | Modeling / Evaluation |
| 04 | Apriori vs FP-Growth (time and memory vs minimum support) | Modeling / Evaluation |
| 05 | High-lift, low-support rules: useful or noise? | Evaluation |
| 06 | First-added products and the rules that follow | Modeling / Evaluation |

## 5. Setup

```bash
python -m venv .venv

# PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Then place the six CSV files in `data/raw/`

## 6. How to run

1. Check the parameters in `src/config.py` (random seed, sample size, support thresholds)
2. Run the notebooks **in order, from 01 to 06**, using "Restart kernel and run all"
   Later notebooks reuse files saved in `data/processed/`
3. On Google Colab: upload the repository, mount the data folder, and make sure `data/raw/` contains the CSV files

## 7. Reproducibility

- Random seed: `42` (see `src/config.py`)
- The product-level analysis uses a random sample of 100,000 orders
  Department and aisle levels use the complete prior orders
- Run times depend on the machine. Compare algorithms within one run, not across machines

## 8. Report

The report (CRISP-DM structure) is in the `report/` folder