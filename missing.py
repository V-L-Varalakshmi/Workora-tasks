missing_values = df.isnull().sum()

print("Missing values in each column:")
display(missing_values.to_frame(name="Missing value count"))

print("Total missing values in the complete dataset:", int(missing_values.sum()))
