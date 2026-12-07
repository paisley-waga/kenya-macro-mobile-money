# Kenya Macroeconomic & Mobile Money Analytics (2010–2026)

An end-to-end data science pipeline analyzing 16+ years of Central Bank of Kenya (CBK) macroeconomic indicators alongside mobile money adoption, transaction velocity, and monetary policy cycles (**January 2010 – October 2026**).

## Project Roadmap
- [x] **Week 1:** Data extraction, date alignment (`Month_End`), feature engineering, and master CSV generation (`202` monthly observations across `17` variables).
- [x] **Week 2:** Exploratory Data Analysis (EDA) and publication-ready visual storytelling (`figures/`).
- [ ] **Week 3:** Time-series forecasting and statistical modeling.
- [ ] **Week 4:** Interactive Streamlit dashboard deployment on Streamlit Community Cloud.

## Key Findings from Exploratory Data Analysis
1. **Structural COVID-19 Shift (March 2020):** Following CBK's zero-fee mobile money directive, monthly agent cash-in/cash-out value jumped permanently from ~KSh 350B to KSh 500B–780B, while average transaction size climbed from ~KSh 2,300 to KSh 3,200–3,700.
2. **2024–2026 Agent Expansion:** Active mobile money agents accelerated sharply from ~320,000 in early 2024 to over **585,000** by late 2026 alongside **98.9M** registered accounts.
3. **Inflation & Nominal Transaction Growth (`r = +0.54`):** Year-over-year mobile money value growth tracks 12-month inflation closely, reflecting higher nominal shilling flows during inflationary cycles.
4. **Monetary Policy Cycles:** Real interest rates (`CBR - 12M Inflation`) turned negative during the 2011–2012 (`-10%`) and 2022–2023 inflation shocks before CBK tightened rates to 18% (2012) and 13% (2024).

## Visual Highlights
### 1. Mobile Money Transaction Value vs. Active Agents
![Mobile Money Expansion](figures/01_mobile_money_expansion.png)

### 2. Monetary Policy Rate (CBR), Inflation & Real Interest Rate
![CBR vs Inflation](figures/02_cbr_vs_inflation.png)

### 3. Mobile Money Usage Behavior
![Mobile Money Behavior](figures/03_mobile_money_behavior.png)

### 4. Macro & Mobile Money Correlation Matrix
![Correlation Heatmap](figures/04_correlation_heatmap.png)

## Repository Structure
```text
kenya-macro-mobile-money/
├── data/
│   ├── raw/          # Untouched CBK CSV exports
│   └── processed/    # Cleaned master dataset (kenya_macro_mobile_master.csv)
├── figures/          # High-resolution EDA charts
├── notebooks/
│   ├── 01_data_cleaning_and_merge.ipynb
│   └── 02_exploratory_data_analysis.ipynb
└── README.md
```
