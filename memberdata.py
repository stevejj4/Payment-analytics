import pandas as pd

def get_member_data():
    member_file_path = r"C:\Users\SHOFCO SUN\OneDrive\Desktop\Data\Member_data.csv"
    member_df = pd.read_csv(member_file_path)
    member_df.columns = member_df.columns.str.strip()
    columns = [
        'Registered By', 'Registration Date', 'Member Name', 'Email',
        'Primary Phone Number', 'Secondary Phone Number', 'ID Type',
        'ID Number', 'Date of Joining SUN', 'Status', 'Policy Matured',
        'Number Of Dependents', 'Ward', 'SubCounty', 'County', 'Group Name',
        'Join Type', 'Registration Fee Paid', 'Shofco ID', 'Date Of Birth'
    ]
    new_member_df = member_df[columns].copy()
    new_member_df['ID Number'] = new_member_df['ID Number'].astype(str).str.strip()
    return new_member_df

# Example of how to use the function
# new_member_df = get_member_data()
# print(new_member_df.head(20))
