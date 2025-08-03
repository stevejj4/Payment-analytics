import pandas as pd

def get_combined_payments():
    # defining Path to Excel file
    file_path = r"C:\Users\SHOFCO SUN\OneDrive\Desktop\Data\SUN_July_Payment_2025.xlsx"

    # defining Sheet names to combine
    sheet_names = ['Payments_1st_7th', 'Payments_8th_11th', 'Payments_12th_20th', 'Payments_21_31st']

    # List to collect DataFrames
    combined_data = []

    for sheet in sheet_names:
        # Reading each sheet; the goal is to preserve the leading zeros in A/C No. and Receipt No.
        df = pd.read_excel(file_path, sheet_name=sheet, dtype={"A/C No.": str, "Receipt No.": str})
        
        # Cleaning column names
        df.columns = df.columns.str.strip()
        
        # Renaming columns for consistency, only if they exist
        rename_map = {
            "Receipt No.": "receipt_no",
            "Completion Time": "completion_time",
            "Paid In": "paid_in",
            "A/C No.": "account_no"
        }
        for old_name, new_name in rename_map.items():
            if old_name in df.columns:
                df = df.rename(columns={old_name: new_name})
        
        # Adding source identifier if needed
        df["source_sheet"] = sheet
        
        # Appending to list
        combined_data.append(df)

    # Concatenate all sheets into one DataFrame
    combined_df = pd.concat(combined_data, ignore_index=True)

    # Ensure 'account_no' is of type string and strip any extra spaces
    combined_df['account_no'] = combined_df['account_no'].astype(str).str.strip()

    return combined_df

# Example of how to use the function
combined_df = get_combined_payments()

# Preview result -- the first 20 rows
print(combined_df.head(20))
print(f"\n✅ Combined total rows: {len(combined_df)}")

# Calculate and display the total amount paid in
if "paid_in" in combined_df.columns:
    total_paid_in = combined_df["paid_in"].sum()
    print(f"\n💰 Total amount paid in: {total_paid_in}")
else:
    print("\n⚠️ 'paid_in' column not found in the combined data.")

# Calculate percentage of 'paid_in' values that are not integers (wrong payments)
if "paid_in" in combined_df.columns:
    not_integer_mask = ~combined_df["paid_in"].apply(lambda x: isinstance(x, int) or (isinstance(x, float) and x.is_integer()))
    wrong_payments_count = not_integer_mask.sum()
    total_payments_count = combined_df["paid_in"].notnull().sum()
    if total_payments_count > 0:
        wrong_payments_pct = (wrong_payments_count / total_payments_count) * 100
        print(f"\n🚩 Percentage of wrong payments (non-integer 'paid_in'): {wrong_payments_pct:.2f}%")
    else:
        print("\n⚠️ No valid 'paid_in' values to analyze for wrong payments.")
else:
    print("\n⚠️ 'paid_in' column not found for wrong payments analysis.")
output_path = r"C:\Users\SHOFCO SUN\OneDrive\Desktop\Data\Combined_July_payment.xlsx"
combined_df.to_excel(output_path, index=False)
print(f"\n✅ Combined sheet saved to: {output_path}")



