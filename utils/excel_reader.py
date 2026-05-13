import pandas as pd
import re

df = pd.read_excel("data/preventive_data.xlsx")

# 🔥 CLEAN COLUMN NAMES AUTOMATICALLY
df.columns = df.columns.str.strip().str.lower()

def normalize(text):
    text = str(text).lower()
    text = text.replace("_", " ")
    text = text.replace("-", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def get_insect_details(insect_name):

    if insect_name == "Unknown":
        return None

    input_name = normalize(insect_name)

    # 🔥 FLEXIBLE COLUMN ACCESS (NO CRASH IF NAME DIFFERENT)
    common_col = None
    sci_col = None

    for col in df.columns:
        if "common" in col:
            common_col = col
        if "scientific" in col:
            sci_col = col

    if common_col is None or sci_col is None:
        return None

    df["norm_common"] = df[common_col].apply(normalize)
    df["norm_scientific"] = df[sci_col].apply(normalize)

    # exact match
    match = df[
        (df["norm_common"] == input_name) |
        (df["norm_scientific"] == input_name)
    ]

    if not match.empty:
        return match.iloc[0].to_dict()

    # partial match fallback
    for _, row in df.iterrows():
        if input_name in row["norm_common"] or input_name in row["norm_scientific"]:
            return row.to_dict()

    return None