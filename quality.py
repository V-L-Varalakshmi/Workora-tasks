print("Attendance values above 100%:", int((df["attendance_pct"] > 100).sum()))
print("Negative study-hour values:", int((df["study_hours_per_week"] < 0).sum()))
print("Students with exactly 0 study hours:", int((df["study_hours_per_week"] == 0).sum()))

attendance_bands = pd.cut(
    df["attendance_pct"],
    bins=[0, 59, 74, 89, 100],
    labels=["Below 60%", "60–74%", "75–89%", "90% or more"]
)
attendance_summary = (
    df.groupby(attendance_bands, observed=True)["final_score"]
      .agg(["count", "mean"])
      .rename(columns={"count": "Students", "mean": "Average final score"})
      .round(1)
)
display(attendance_summary)
