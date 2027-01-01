plot_data = df[["study_hours_per_week", "final_score"]].dropna()

plt.figure(figsize=(8, 5))
plt.scatter(
    plot_data["study_hours_per_week"],
    plot_data["final_score"],
    alpha=0.7
)
plt.xlabel("Study hours per week")
plt.ylabel("Final score")
plt.title("Study Hours per Week vs Final Score")
plt.tight_layout()
plt.show()

correlation = plot_data["study_hours_per_week"].corr(plot_data["final_score"])
print("Students included in scatter plot:", len(plot_data))
print("Correlation (r) between study hours and final score:", round(correlation, 2))
