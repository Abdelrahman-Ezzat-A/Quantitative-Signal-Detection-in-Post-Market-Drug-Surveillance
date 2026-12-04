from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
DEMO_PATH = BASE_DIR / "DEMO_pbi.parquet"
DRUG_PATH = BASE_DIR / "DRUG_pbi.parquet"
OUTPUT_PATH = BASE_DIR / "Drug_PS_Summary.parquet"

TOP_N_DRUGS = 200

print("1) Loading DRUG...")
drug = pd.read_parquet(DRUG_PATH, columns=["primaryid", "drugname_std", "role_cod"])


drugs_per_case = drug.groupby("primaryid").size().rename("drug_count")

drug_ps = (
    drug.loc[drug["role_cod"] == "PS", ["primaryid", "drugname_std"]]
    .dropna(subset=["drugname_std"])
    .drop_duplicates(subset=["primaryid", "drugname_std"])
)
del drug

top_drugs = set(drug_ps["drugname_std"].value_counts().head(TOP_N_DRUGS).index)
drug_ps["drugname_std"] = drug_ps["drugname_std"].where(
    drug_ps["drugname_std"].isin(top_drugs), "Other Drugs"
)
drug_ps = drug_ps.drop_duplicates(subset=["primaryid", "drugname_std"])

print("2) Loading DEMO...")
demo_cols = [
    "primaryid",
    "fda_dt_parsed",
    "occr_country",
    "sex_std",
    "age_group_std",
    "occp_desc",
    "i_f_code",
    "is_serious",
    "is_death",
]
demo = pd.read_parquet(DEMO_PATH, columns=demo_cols)

demo["Year"] = pd.to_datetime(demo["fda_dt_parsed"], errors="coerce").dt.year.fillna(0).astype("int16")
demo.drop(columns=["fda_dt_parsed"], inplace=True)

demo["Report Type"] = demo["i_f_code"].map({"I": "Initial", "F": "Follow-Up"}).fillna("Unknown")
demo.drop(columns=["i_f_code"], inplace=True)

cat_cols = ["occr_country", "sex_std", "age_group_std", "occp_desc", "Report Type"]
for c in cat_cols:
    demo[c] = demo[c].fillna("Unknown").astype("category")

demo["is_death"] = demo["is_death"].fillna(0).astype("int8")
demo["is_serious"] = demo["is_serious"].fillna(0).astype("int8")

print("3) Merging & Aggregating...")
df = (
    drug_ps
    .merge(demo, on="primaryid", how="inner")
    .merge(drugs_per_case, on="primaryid", how="left")
)
del drug_ps, demo, drugs_per_case

df["drug_count"] = df["drug_count"].fillna(1).astype("int16")

group_cols = ["drugname_std", "Year", "occr_country", "sex_std", "age_group_std", "occp_desc", "Report Type"]

summary = (
    df.groupby(group_cols, observed=True, dropna=False)
    .agg(
        PS_Reports=("primaryid", "count"),
        PS_Deaths=("is_death", "sum"),
        PS_Serious=("is_serious", "sum"),
        Total_Drug_Mentions=("drug_count", "sum"),
    )
    .reset_index()
)

for c in ["drugname_std"] + cat_cols:
    summary[c] = summary[c].astype(str)

summary.to_parquet(OUTPUT_PATH, index=False, compression="snappy")
print(f"Done! Saved {len(summary):,} rows to {OUTPUT_PATH}")