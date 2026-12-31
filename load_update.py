uploaded = files.upload()

csv_files = [name for name in uploaded if name.lower().endswith(".csv")]
if not csv_files:
    raise FileNotFoundError(
        "No CSV file was uploaded. Extract the Workora Task Kit ZIP and upload its student-scores CSV."
    )

file_name = csv_files[0]
df = pd.read_csv(file_name)

if df.empty:
    raise ValueError("The uploaded CSV has no data rows. Please check that you selected the correct file.")

print("Dataset loaded successfully.")
print("File:", file_name)
print("Number of rows and columns:", df.shape)
