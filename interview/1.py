import requests
import pandas as pd

URL = "https://www.chinamoney.com.cn/ags/ms/cm-u-bond-md/BondInfo"

params = {
    "bondType": "Treasury Bond",
    "issueYear": "2023",
    "pageNum": 1,
    "pageSize": 50
}

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

all_records = []

while True:
    response = requests.get(URL, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()

    records = data.get("records", [])
    if not records:
        break

    for r in records:
        all_records.append({
            "ISIN": r.get("isin"),
            "Bond Code": r.get("bondCode"),
            "Issuer": r.get("issuer"),
            "Bond Type": r.get("bondType"),
            "Issue Date": r.get("issueDate"),
            "Latest Rating": r.get("latestRating")
        })

    if params["pageNum"] >= data.get("pages", 0):
        break
    params["pageNum"] += 1

df = pd.DataFrame(all_records)
df.to_csv("treasury_bond_2023.csv", index=False, encoding="utf-8-sig")
