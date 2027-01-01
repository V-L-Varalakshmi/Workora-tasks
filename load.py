import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_FILE = "ml_student_scores_v1.csv"

# In Google Colab, upload the CSV if it is not already in the session.
if not Path(DATA_FILE).exists():
    try:
        from google.colab import files
        print("Please select ml_student_scores_v1.csv from the extracted Workora Task Kit.")
        uploaded = files.upload()
        if DATA_FILE not in uploaded and not Path(DATA_FILE).exists():
            csv_candidates = [name for name in uploaded if name.lower().endswith(".csv")]
            if not csv_candidates:
                raise FileNotFoundError("No CSV file was uploaded.")
            DATA_FILE = csv_candidates[0]
    except ImportError:
        raise FileNotFoundError(
            "CSV file not found. Place ml_student_scores_v1.csv in the same folder as this notebook."
        )

df = pd.read_csv(DATA_FILE)

print("Dataset shape (rows, columns):", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nColumn data types:")
print(df.dtypes)
print("\nFirst 10 rows:")
display(df.head(10))
