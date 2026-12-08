import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sector_performance_monthly.csv")
df["year_month"] = pd.to_datetime(df["year_month"])

# Chart 1: average monthly return by sector
avg = df.groupby("sector")["avg_return"].mean().sort_values()
avg.plot(kind="barh", figsize=(8, 6), title="Average Monthly Return by Sector")
plt.xlabel("Average return")
plt.tight_layout()
plt.show()

# Chart 2: Banking average close price over time
bank = df[df["sector"] == "Banking"]
plt.figure(figsize=(8, 4))
plt.plot(bank["year_month"], bank["avg_close"])
plt.title("Banking Sector: Average Close Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.tight_layout()
plt.show()

# Chart 3: Banking average return by year
bank = bank.copy()
bank["year"] = bank["year_month"].dt.year
yearly = bank.groupby("year")["avg_return"].mean()
yearly.plot(kind="bar", figsize=(8, 4), title="Banking Sector: Average Return by Year")
plt.xlabel("Year")
plt.ylabel("Average return")
plt.tight_layout()
plt.show()
