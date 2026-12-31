plot_data = df[[study_col, score_col]].dropna()

if plot_data.empty:
    raise ValueError("There are no rows with both study hours and final scores available.")

plt.figure(figsize=(8, 5))
sns.scatterplot(data=plot_data, x=study_col, y=score_col)
plt.title("Study Hours vs Final Score")
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.tight_layout()
plt.show()
