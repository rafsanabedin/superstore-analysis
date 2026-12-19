"""Superstore business analysis: discount/profit and shipping performance.
Run: python analysis.py  -> prints answers, writes dashboard.html"""
import json, pandas as pd

URL = "https://raw.githubusercontent.com/leonism/sample-superstore/master/data/superstore.csv"
df = pd.read_csv(URL, encoding="latin-1")
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

# Q1: Where are we losing money, and does discounting explain it?
sub = df.groupby("Sub-Category")[["Sales", "Profit"]].sum().sort_values("Profit")
df["Discount Band"] = pd.cut(df["Discount"], [-0.01, 0, 0.2, 0.4, 1],
                             labels=["0%", "1-20%", "21-40%", ">40%"])
band = df.groupby("Discount Band", observed=True).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
band["Margin %"] = band["Profit"] / band["Sales"] * 100
print("Q1 loss-making sub-categories:\n", sub[sub.Profit < 0].round(0))
print("\nQ1 margin by discount band:\n", band.round(1))

# Q2: Does ship mode / region change delivery time (supply chain)?
mode = df.groupby("Ship Mode")["Ship Days"].mean().sort_values()
region = df.groupby("Region").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Days=("Ship Days", "mean"))
print("\nQ2 avg ship days by mode:\n", mode.round(2))
print("\nQ2 by region:\n", region.round(1))

monthly = df.set_index("Order Date")["Sales"].resample("MS").sum()
total = dict(sales=df.Sales.sum(), profit=df.Profit.sum(), orders=df["Order ID"].nunique(),
             margin=df.Profit.sum() / df.Sales.sum() * 100)

data = dict(
    total=total,
    sub=dict(labels=list(sub.index), profit=sub.Profit.round(0).tolist()),
    band=dict(labels=list(band.index.astype(str)), margin=band["Margin %"].round(1).tolist()),
    mode=dict(labels=list(mode.index), days=mode.round(2).tolist()),
    region=dict(labels=list(region.index), sales=region.Sales.round(0).tolist(), profit=region.Profit.round(0).tolist()),
    monthly=dict(labels=[d.strftime("%b %Y") for d in monthly.index], sales=monthly.round(0).tolist()),
)

TEMPLATE = open("template.html").read() if __import__("os").path.exists("template.html") else None
if TEMPLATE:
    open("dashboard.html", "w").write(TEMPLATE.replace("__DATA__", json.dumps(data)))
    print("\nWrote dashboard.html")
