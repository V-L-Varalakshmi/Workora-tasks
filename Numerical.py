print("Number of rows in the dataset:", len(df))
print("Rows used in the scatter plot:", len(plot_data))
print("Average final score:", round(score_data.mean(), 2))
print("Lowest final score:", round(score_data.min(), 2))
print("Highest final score:", round(score_data.max(), 2))
print("Average study hours:", round(plot_data[study_col].mean(), 2))

if len(plot_data) >= 2 and plot_data[study_col].nunique() > 1 and plot_data[score_col].nunique() > 1:
    correlation = plot_data[study_col].corr(plot_data[score_col])
    print("Correlation between study hours and final score:", round(correlation, 3))
else:
    correlation = None
    print("Correlation cannot be calculated reliably because there are not enough varying paired values.")

print("\nInterpretation guide:")
if correlation is not None:
    if correlation >= 0.5:
        print("The data shows a fairly strong positive linear association.")
    elif correlation >= 0.2:
        print("The data shows a weak-to-moderate positive linear association.")
    elif correlation > -0.2:
        print("The data shows little linear association.")
    elif correlation > -0.5:
        print("The data shows a weak-to-moderate negative linear association.")
    else:
        print("The data shows a fairly strong negative linear association.")
