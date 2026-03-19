# This script updates sources/BROGGI.xlsx with data from ettcbotique_v0.1.json, matching by product name or SKU if present.
import json
import pandas as pd
import os
import re

# Paths
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
json_path = os.path.join(project_root, 'broggi', 'ettcbotique_v0.1.json')
excel_path = os.path.join(project_root, 'sources', 'BROGGI.xlsx')

# Load JSON data
with open(json_path, encoding='utf-8') as f:
    json_data = json.load(f)

# Load Excel data
excel_df = pd.read_excel(excel_path)

# Prepare update columns (add if not present)
update_cols = [
    ('image_url', 'Image URL'),  # Prioritize Image URL
    ('product_url', 'Product URL'),
    ('price', 'Price'),
    ('availability', 'Availability'),
    ('product_type', 'Product Type'),
    ('description', 'Item Description'),
    ('color', 'Color'),
]
# Ensure all columns exist and move 'Image URL' to column F (index 5)
for _, col in update_cols:
    if col not in excel_df.columns:
        excel_df[col] = None
# Move 'Image URL' to column F (index 5, 0-based index 5)
cols = list(excel_df.columns)
if 'Image URL' in cols:
    cols = [c for c in cols if c != 'Image URL']
    cols.insert(5, 'Image URL')
    excel_df = excel_df[cols]

# Helper: extract code from description (e.g., AB-1260500022 or AB-1260500022, get 1260500022)
def extract_code(description):
    if not isinstance(description, str):
        return None
    m = re.search(r'AB-(\d{9,12})', description)
    if m:
        return m.group(1)
    # fallback: any 8+ digit number
    m2 = re.search(r'(\d{8,12})', description)
    if m2:
        return m2.group(1)
    return None

# Build a list of JSON records with a 'match_code' field
json_records = []
for rec in json_data:
    code = rec.get('sku')
    if code is None or pd.isna(code) or str(code).strip() == '':
        code = extract_code(rec.get('description', ''))
    if code:
        # Also add shortened code (last 9, 8, 7 digits) for partial matches
        code_variants = [str(code)]
        if len(str(code)) > 8:
            code_variants.append(str(code)[-9:])
        if len(str(code)) > 7:
            code_variants.append(str(code)[-8:])
        if len(str(code)) > 6:
            code_variants.append(str(code)[-7:])
    else:
        code_variants = []
    json_records.append({**rec, 'match_codes': code_variants})

# For each Excel row, try to match any code variant as substring in 'Mfr Catalog No.'
for idx, row in excel_df.iterrows():
    mfr = str(row['Mfr Catalog No.']).replace(' ', '') if 'Mfr Catalog No.' in row and pd.notna(row['Mfr Catalog No.']) else ''
    if not mfr or mfr.lower() == 'nan':
        continue
    for rec in json_records:
        for code in rec['match_codes']:
            if code and code in mfr:
                # Prioritize Image URL update
                for json_col, excel_col in update_cols:
                    if pd.notna(rec.get(json_col, None)):
                        excel_df.at[idx, excel_col] = rec[json_col]
                break  # Only update once per record

# Save back to Excel
excel_df.to_excel(excel_path, index=False)
print("sources/BROGGI.xlsx updated with data from ettcbotique_v0.1.json (by code/substring match)")
