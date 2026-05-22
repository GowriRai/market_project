import pandas as pd

data = pd.read_csv("market_data.csv")

columns = input("Enter columns: ")
rows = int(input("Enter rows: "))
year = int(input("Enter year: "))
brands = input("Enter brands: ")

cols = [c.strip() for c in columns.split(",")]
brand_list = [b.strip().lower() for b in brands.split(",")]

try:
    # Ensure brand is always included
    display_cols = list(set(cols + ["brand"]))
    required_cols = list(set(display_cols + ["year"]))

    data = pd.read_csv("market_data.csv", usecols=required_cols)

    filtered = data[
        (data["year"] == year) &
        (data["brand"].str.lower().isin(brand_list))
    ]

    print("\n✅ Result:\n")
    print(filtered[display_cols].head(rows))

except Exception as e:
    print("\n❌ Error:", e)