import pandas as pd

# 1. read the Excel file
df = pd.read_excel("data/raw/online_retail_II.xlsx")
# 2. keep only rows with a real price
clean = df[df["Price"] > 0].copy()
# 3. add the Sales column
clean["Sales"] = clean["Quantity"] * clean["Price"]
# 4. one total per day
daily = clean.groupby(clean["InvoiceDate"].dt.date)["Sales"].sum().round(2)

daily.to_csv("data/daily_sales.csv")
print("Days saved:", len(daily))

