import pandas as pd
from julyPayments import get_combined_payments
from memberdata import get_member_data

combined_df = get_combined_payments()
new_member_df = get_member_data()

# Merge payments and member data
merged_df = combined_df.merge(new_member_df, left_on='account_no', right_on='ID Number', how='left')

print(merged_df.head(20))
print(f"\n✅ Merged total rows: {len(merged_df)}")

#merge_df.columns
#columns display
print("\nColumns in merged DataFrame:") 
print(merged_df.columns.tolist())

# Calculate total collections per SubCounty
if "paid_in" in merged_df.columns and "SubCounty" in merged_df.columns:
    collections_per_subcounty = merged_df.groupby("SubCounty")["paid_in"].sum()
    print("\n💰 Total collections per SubCounty:")
    print(collections_per_subcounty)
else:
    print("\n⚠️ 'paid_in' or 'SubCounty' column not found")

# Filter for members where County is 'Machakos'
machakos_df = merged_df[merged_df['County'].str.strip().str.lower() == 'machakos']

# Mark members as 'active' if paid_in > 100
machakos_df['expected_status'] = machakos_df['paid_in'].apply(lambda x: 'Active' if pd.notnull(x) and x > 100 else 'Inactive')

# Find members whose actual status does not match expected status
wrong_status_mask = (machakos_df['expected_status'] == 'Active') & (machakos_df['Status'].str.lower() != 'active')
wrong_status_count = wrong_status_mask.sum()
active_members_count = (machakos_df['expected_status'] == 'Active').sum()

if active_members_count > 0:
    wrong_status_pct = (wrong_status_count / active_members_count) * 100
    print(f"\n🚩 [Machakos] Members with wrong status: {wrong_status_count}")
    print(f"🚩 [Machakos] Percentage of active members with wrong status: {wrong_status_pct:.2f}%")
else:
    print("\n⚠️ No Machakos members qualify as 'active' based on paid_in > 100 criteria.")

# Export Machakos members with wrong status to Excel
wrong_status_members = machakos_df[wrong_status_mask]
output_path = r"C:\Users\SHOFCO SUN\OneDrive\Desktop\Data\Machakos_wrong_status_members.xlsx"
wrong_status_members.to_excel(output_path, index=False)
print(f"\n✅ Excell file of Machakos members with wrong status saved to: {output_path}")