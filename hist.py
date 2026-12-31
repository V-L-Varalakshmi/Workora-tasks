score_data = df[score_col].dropna()

if score_data.empty:
    raise ValueError("The final-score column has no usable numeric values. Check the selected column.")

plt.figure(figsize=(8, 5))
plt.hist(score_data, bins=15, edgecolor="black")
plt.title("Distribution of Final Scores")
plt.xlabel("Final Score")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.show()
