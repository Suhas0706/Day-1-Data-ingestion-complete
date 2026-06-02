import pandas as pd
fund_master = pd.read_csv("data/raw/fund_master.csv")

print(fund_master["fund_house"].nunique())

print(
    fund_master["fund_house"]
    .sort_values()
    .unique()
)

print(
    fund_master["category"]
    .unique()
)

print(
    fund_master["sub_category"]
    .unique()
)

print(
    fund_master["risk_category"]
    .value_counts()
)

fund_master = pd.read_csv("data/raw/fund_master.csv")
nav_history = pd.read_csv("data/raw/nav_history.csv")

master_codes = set(fund_master["amfi_code"])

nav_codes = set(nav_history["amfi_code"])

missing_codes = master_codes - nav_codes

print("Missing AMFI Codes:")
print(len(missing_codes))

print(missing_codes)


print("="*50)
print("DATA QUALITY SUMMARY")
print("="*50)

print(f"Fund Master Rows: {len(fund_master)}")
print(f"NAV Rows: {len(nav_history)}")

print(f"Missing Codes: {len(missing_codes)}")

print(
    f"Duplicate Master Records: "
    f"{fund_master.duplicated().sum()}"
)

print(
    f"Duplicate NAV Records: "
    f"{nav_history.duplicated().sum()}"
)

print("="*50)
print("DATA QUALITY SUMMARY")
print("="*50)

print(f"Fund Master Rows: {len(fund_master)}")
print(f"NAV Rows: {len(nav_history)}")

print(f"Missing Codes: {len(missing_codes)}")

print(
    f"Duplicate Master Records: "
    f"{fund_master.duplicated().sum()}"
)

print(
    f"Duplicate NAV Records: "
    f"{nav_history.duplicated().sum()}"
)