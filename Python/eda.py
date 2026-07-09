import os
# pyrefly: ignore [missing-import]
import pandas as pd
# pyrefly: ignore [missing-import]
import numpy as np
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
# pyrefly: ignore [missing-import]
import seaborn as sns

def generate_eda_charts():
    csv_path = os.path.join("Dataset", "hr_employee_attrition_clean.csv")
    images_dir = "Images"
    
    print("--- Starting Exploratory Data Analysis ---")
    
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Cleaned CSV dataset not found at: {csv_path}. Please run Python/data_cleaning.py first.")
        
    os.makedirs(images_dir, exist_ok=True)
    
    # Set seaborn theme for premium look
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({
        'figure.figsize': (10, 6),
        'axes.titlesize': 14,
        'axes.labelsize': 12,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'figure.autolayout': True
    })
    
    # Palette definition: Slate Blue for "No Attrition", Soft Coral for "Attrition"
    colors_attrition = {"No": "#4A6FA5", "Yes": "#D95D39"}
    primary_color = "#335C67"
    accent_palette = ["#335C67", "#E09F3E", "#9E2A2B", "#540B0E"]
    
    # Load dataset
    df = pd.read_csv(csv_path)
    
    # 1. Attrition Count Plot
    plt.figure()
    ax = sns.countplot(x="Attrition", data=df, hue="Attrition", palette=colors_attrition, legend=False)
    plt.title("Employee Attrition Count Overview")
    plt.xlabel("Attrition Status")
    plt.ylabel("Number of Employees")
    # Add values on top of bars
    for p in ax.patches:
        ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height() + 10),
                    ha='center', va='center', fontsize=10, color='black', xytext=(0, 5),
                    textcoords='offset points')
    plt.savefig(os.path.join(images_dir, "attrition_count.png"), dpi=150)
    plt.close()
    print("Saved: attrition_count.png")
    
    # 2. Salary Distribution
    plt.figure()
    sns.histplot(x="MonthlyIncome", data=df, kde=True, color=primary_color, bins=30)
    plt.title("Monthly Income (Salary) Distribution")
    plt.xlabel("Monthly Income (₹)")
    plt.ylabel("Count")
    plt.savefig(os.path.join(images_dir, "salary_distribution.png"), dpi=150)
    plt.close()
    print("Saved: salary_distribution.png")
    
    # 3. Age Distribution
    plt.figure()
    sns.histplot(x="Age", data=df, kde=True, color="#E09F3E", bins=25)
    plt.title("Employee Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.savefig(os.path.join(images_dir, "age_distribution.png"), dpi=150)
    plt.close()
    print("Saved: age_distribution.png")
    
    # 4. Department Analysis: Employee Count and Attrition Rate
    plt.figure()
    dept_attrition = df.groupby(["Department", "Attrition"]).size().unstack(fill_value=0)
    dept_attrition_pct = dept_attrition.div(dept_attrition.sum(axis=1), axis=0) * 100
    
    # Plotting Stacked Bar Chart for Attrition Rate by Dept
    ax = dept_attrition_pct.plot(kind="bar", stacked=True, color=["#4A6FA5", "#D95D39"])
    plt.title("Attrition Proportions within Departments")
    plt.xlabel("Department")
    plt.ylabel("Percentage (%)")
    plt.xticks(rotation=0)
    plt.legend(title="Attrition")
    # Annotate percentages
    for p in ax.patches:
        width, height = p.get_width(), p.get_height()
        x, y = p.get_xy() 
        if height > 5:  # Only label if substantial enough to fit
            ax.text(x + width/2, 
                    y + height/2, 
                    f'{height:.1f}%', 
                    horizontalalignment='center', 
                    verticalalignment='center',
                    color='white',
                    fontweight='bold')
    plt.savefig(os.path.join(images_dir, "department_analysis.png"), dpi=150)
    plt.close()
    print("Saved: department_analysis.png")
    
    # 5. Gender Ratio
    plt.figure()
    gender_counts = df["Gender"].value_counts()
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=90,
            colors=["#335C67", "#E09F3E"], wedgeprops={'edgecolor': 'white', 'linewidth': 2})
    plt.title("Gender Distribution")
    plt.savefig(os.path.join(images_dir, "gender_ratio.png"), dpi=150)
    plt.close()
    print("Saved: gender_ratio.png")
    
    # 6. Overtime Impact on Attrition
    plt.figure()
    ot_attrition = df.groupby(["OverTime", "Attrition"]).size().unstack(fill_value=0)
    ot_attrition_pct = ot_attrition.div(ot_attrition.sum(axis=1), axis=0) * 100
    
    ax = ot_attrition_pct.plot(kind="bar", stacked=True, color=["#4A6FA5", "#D95D39"])
    plt.title("Impact of Overtime on Attrition")
    plt.xlabel("Works Overtime?")
    plt.ylabel("Percentage (%)")
    plt.xticks(rotation=0)
    plt.legend(title="Attrition")
    for p in ax.patches:
        width, height = p.get_width(), p.get_height()
        x, y = p.get_xy() 
        if height > 5:
            ax.text(x + width/2, 
                    y + height/2, 
                    f'{height:.1f}%', 
                    horizontalalignment='center', 
                    verticalalignment='center',
                    color='white',
                    fontweight='bold')
    plt.savefig(os.path.join(images_dir, "overtime_impact.png"), dpi=150)
    plt.close()
    print("Saved: overtime_impact.png")
    
    # 7. Correlation Heatmap
    # Select key numeric features for correlation analysis
    numeric_features = [
        "Age", "DailyRate", "DistanceFromHome", "Education", "EnvironmentSatisfaction", 
        "HourlyRate", "JobInvolvement", "JobLevel", "JobSatisfaction", "MonthlyIncome", 
        "NumCompaniesWorked", "PercentSalaryHike", "PerformanceRating", "RelationshipSatisfaction", 
        "TotalWorkingYears", "TrainingTimesLastYear", "WorkLifeBalance", "YearsAtCompany", 
        "YearsInCurrentRole", "YearsSinceLastPromotion", "YearsWithCurrManager"
    ]
    
    # Intersect with available columns to avoid issues if any columns were dropped
    numeric_cols = [col for col in numeric_features if col in df.columns]
    
    plt.figure(figsize=(14, 10))
    corr_matrix = df[numeric_cols].corr()
    
    # Create mask for upper triangle
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    
    sns.heatmap(corr_matrix, mask=mask, annot=False, cmap="coolwarm", vmin=-1, vmax=1, center=0,
                square=True, linewidths=.5, cbar_kws={"shrink": .8})
    plt.title("Correlation Matrix of Employee Metrics", fontsize=16)
    plt.savefig(os.path.join(images_dir, "correlation_heatmap.png"), dpi=150)
    plt.close()
    print("Saved: correlation_heatmap.png")
    
    print("--- Exploratory Data Analysis Complete ---")

if __name__ == "__main__":
    generate_eda_charts()
