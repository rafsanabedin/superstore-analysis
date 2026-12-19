# Superstore Profit & Shipping Analysis
Dataset: https://raw.githubusercontent.com/leonism/sample-superstore/master/data/superstore.csv (Superstore sample data)

## Business questions
1. Which sub-categories lose money, and does discounting explain it?
   - Tables, Bookcases and Supplies are loss-making. Margin is 29.5% with no discount, 11.9% at 1-20%, -15.3% at 21-40% and -77.4% above 40%.
2. How does ship mode and region affect delivery time?
   - Same Day 0.04 days, First Class 2.2, Second Class 3.2, Standard Class 5.0. Regions are similar (3.9-4.1 days); Central has the weakest profit.

## Run
pip install -r requirements.txt && python analysis.py  (writes dashboard.html)
