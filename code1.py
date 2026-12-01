import pandas as pd

# df1 = pd.read_csv('india.csv')
# df2 = pd.read_csv('africa.csv') 
# df3 = pd.read_csv('pakistan.csv')
# combined_df = pd.concat([df1, df2, df3], ignore_index=True)

df3 = pd.read_csv('cleaned_data.csv')


combined_df = pd.concat([ df3], ignore_index=True)

combined_df.to_csv('combined_file.csv', index=False)

print("Combined file saved as combined_file.csv")
