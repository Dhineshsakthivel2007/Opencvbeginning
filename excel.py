# Data for Unit Economics
import pandas as pd
data_unit_economics = {
    "Category": [
        "Revenue per Unit (₹)", "Cost of Goods Sold (COGS) (₹)", "Contribution Margin (₹)", 
        "Customer Acquisition Cost (CAC) (₹)", "Lifetime Value (LTV) (₹)"
    ],
    "Description": [
        "Price of the ROV (based on market research)", "Manufacturing cost (Thrusters, ESCs, etc.)", 
        "Revenue per Unit - COGS", "Marketing and sales cost per customer", 
        "Total revenue expected from a customer"
    ],
    "Amount (₹)": [
        150000, 100000, 50000, 20000, 200000
    ]
}

# Create DataFrame for Unit Economics
df_unit_economics = pd.DataFrame(data_unit_economics)

# Save to Excel
file_path_unit_economics = "/mnt/data/ROV_Unit_Economics.xlsx"
df_unit_economics.to_excel(file_path_unit_economics, index=False)

file_path_unit_economics
