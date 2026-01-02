import pandas as pd 
import os
import json
from helper import calculate_total, format_currency
script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'data', 'sales.csv')

# Check if file exists before trying to read
if not os.path.exists(csv_path):
    print(f"Error: File not found at {csv_path}")
    print(f"Current directory: {os.getcwd()}")
    print(f"Script directory: {script_dir}")
    exit(1)

df = pd.read_csv(csv_path)
print("CSV data:")
print('current', os.getcwd())
print(df)

print(f'\nShape: {df.shape[0]}, rows, {df.shape[1]} columns')

totals = []

for index, row in df.iterrows():
    total = (calculate_total(row['quantity'], row['price']))
    totals.append(total)

df['total'] = totals

grand_totals = df['total'].sum()
grand_totals_formated = []
formated_totals = []
for index, row in df.iterrows():
    formated_total = format_currency(row['total'])
    formated_totals.append(formated_total)
    print(f'{row['product']}: {formated_total}')
    
df["grand_total"] = grand_totals

for index, row in df.iterrows():
    formated_grand_total = format_currency(row['grand_total'])
    grand_totals_formated.append(formated_grand_total)

df['total'] = formated_totals
df['grand_total'] = grand_totals_formated

print('\nSales Data:')
print(df)
if os.path.exists("sales-analysis/output"):
    df.to_json("sales-analysis/output/sales_data.json", orient="records", indent=2)
    df.to_excel("sales-analysis/output/sales_data.xlsx", index=False)
    df.to_csv("sales-analysis/output/sales_data_with_total.csv", index=False)
    print('nothing here coucou')
    
elif not os.path.exists("sales-analysis/output"):
    os.mkdir("sales-analysis/output")
    df.to_json("sales-analysis/output/sales_data.json", orient="records", indent=2)
    df.to_excel("sales-analysis/output/sales_data.xlsx", index=False)
    df.to_csv("sales-analysis/output/sales_data_with_total.csv", index=False)
else:
    os.mkdir("output")
    df.to_json("sales-analysis/output/sales_data.json", orient="records", indent=2)
    df.to_excel("sales-analysis/output/sales_data.xlsx", index=False)
    df.to_csv("sales-analysis/output/sales_data_with_total.csv", index=False)
        


