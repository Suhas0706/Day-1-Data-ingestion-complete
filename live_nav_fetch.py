import requests
import pandas as pd

SCHEME_CODE = 125497

url = f"https://api.mfapi.in/mf/{SCHEME_CODE}"

response = requests.get(url)

data = response.json()

nav_df = pd.DataFrame(data["data"])

nav_df.to_csv(
    "data/raw/hdfc_top100_live_nav.csv",
    index=False
)

print("NAV data saved successfully")
print(nav_df.head())


import requests
import pandas as pd

schemes = {
    "SBI_Bluechip":119551,
    "ICICI_Bluechip":120503,
    "Nippon_Large_Cap":118632,
    "Axis_Bluechip":119092,
    "Kotak_Bluechip":120841
}

for fund_name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    data = response.json()

    nav_df = pd.DataFrame(data["data"])

    filename = f"data/raw/{fund_name}.csv"

    nav_df.to_csv(filename,index=False)

    print(f"{fund_name} saved")

    fund_master = pd.read_csv("data/raw/SBI_Bluechip.csv")