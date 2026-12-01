import pandas as pd

df_pakistan = pd.read_csv('pakistan.csv')
df_india    = pd.read_csv('india.csv')
df_africa   = pd.read_csv('africa.csv')

for df in [df_pakistan, df_india, df_africa]:
    if 'Country' in df.columns:
        df.drop(columns=['Country'], inplace=True)
    if 'BMI_Category' in df.columns:
        df.drop(columns=['BMI_Category'], inplace=True)

df_merged = pd.concat([df_pakistan, df_india, df_africa], ignore_index=True)

df_merged.to_csv('merged_data_final.csv', index=False)

print(" فقط سه دیتا کنار هم قرار گرفتند — بدون ")