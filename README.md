# Kenya Macroeconomic & Mobile Money Analytics (2010–2026)

An end-to-end data science pipeline and interactive **Streamlit** dashboard analyzing 16+ years of **Central Bank of Kenya (CBK)** macroeconomic indicators alongside mobile money adoption, transaction velocity, and monetary policy cycles (**January 2010 – October 2026**).

## Project Roadmap
- [x] **Week 1:** Data extraction, date alignment (`Month_End`), feature engineering, and master CSV generation (`202` monthly observations across `17` variables).
- [x] **Week 2:** Exploratory Data Analysis (EDA) and publication-ready visual storytelling (`figures/`).
- [x] **Week 3:** Seasonal decomposition, Damped Holt-Winters 12-month forecasting (`3.55%` out-of-sample MAPE), and macro driver regression (`Ridge` & `Random Forest`).
- [x] **Week 4:** Interactive Streamlit dashboard (`app.py`) deployed on Streamlit Community Cloud.

## Key Analytical Findings
1. **Structural COVID-19 Shift (March 2020):** Permanent jumps in cash-in/cash-out values and average transaction sizes following CBK directives.
2. **2024–2026 Agent Expansion:** Growth to ~585,717 active agents and 98.91M registered accounts by October 2026.
3. **Predictable Annual Seasonality (`3.55%` Forecast MAPE):** Captures December festive surges and early-year pullbacks.
4. **Monetary Policy Cycles:** Tracks real interest rate shifts across historical inflation shocks and CBK rate adjustments.

## Visual Highlights
* Mobile Money Expansion & CBR vs Inflation (`figures/01_mobile_money_expansion.png`, `figures/02_cbr_vs_inflation.png`)
* Behavioral Shifts & Correlation Matrix (`figures/03_mobile_money_behavior.png`, `figures/04_correlation_heatmap.png`)
* Seasonal Decomposition & 12-Month Forecast (`figures/05_seasonal_decomposition.png`, `figures/06_holt_winters_forecast.png`, `figures/07_driver_feature_importance.png`)

## Run Locally
```bash
git clone https://github.com
cd kenya-macro-mobile-money
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
