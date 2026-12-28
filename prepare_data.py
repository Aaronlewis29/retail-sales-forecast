import pandas as pd

# 1. read both sheets, without counting 1-9 Dec 2010 twice
path = "data/raw/online_retail_II.xlsx"
first = pd.read_excel(path, sheet_name=0)
second = pd.read_excel(path, sheet_name=1)
first = first[first["InvoiceDate"] < "2010-12-01"]
df = pd.concat([first, second])
# 2. keep only rows with a real price
clean = df[df["Price"] > 0].copy()
# 3. add the Sales column
clean["Sales"] = clean["Quantity"] * clean["Price"]
# 4. one total per day
daily = clean.groupby(clean["InvoiceDate"].dt.date)["Sales"].sum().round(2)

daily.to_csv("data/daily_sales.csv")
print("Days saved:", len(daily))