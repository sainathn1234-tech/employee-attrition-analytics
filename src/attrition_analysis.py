import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("=" * 50)
print("EMPLOYEE ATTRITION ANALYSIS")
print("=" * 50)

print("\nRows, Columns:", df.shape)

# ==========================================
# Overall Attrition Analysis
# ==========================================

print("\nAttrition Counts:")
print(df['Attrition'].value_counts())

print("\nAttrition Percentage:")
print((df['Attrition'].value_counts(normalize=True) * 100).round(2))

overall_attrition_rate = (
    df['Attrition']
    .value_counts(normalize=True)['Yes']
    * 100
)

print(f"\nOverall Attrition Rate: {overall_attrition_rate:.2f}%")

# ==========================================
# Chart 1: Attrition Distribution
# ==========================================

ax = df['Attrition'].value_counts().plot(
    kind='bar',
    figsize=(6,4)
)

plt.title('Employee Attrition Distribution')
plt.xlabel('Attrition')
plt.ylabel('Employees')

for i, v in enumerate(df['Attrition'].value_counts()):
    ax.text(i, v + 10, str(v), ha='center')

plt.tight_layout()
plt.savefig('attrition_distribution.png')
plt.close()

# ==========================================
# Chart 2: Department Attrition Rate
# ==========================================

dept_rate = (
    pd.crosstab(
        df['Department'],
        df['Attrition'],
        normalize='index'
    ) * 100
)

print("\nDepartment Attrition Rate (%):")
print(dept_rate.round(2))

dept_rate_yes = dept_rate['Yes'].sort_values(
    ascending=False
)

ax = dept_rate_yes.plot(
    kind='bar',
    figsize=(8,5)
)

plt.title('Attrition Rate by Department (%)')
plt.ylabel('Attrition Rate (%)')
plt.xlabel('Department')

for i, v in enumerate(dept_rate_yes):
    ax.text(i, v + 0.5, f'{v:.1f}%', ha='center')

plt.tight_layout()
plt.savefig('department_attrition_rate.png')
plt.close()

# ==========================================
# Chart 3: Overtime Attrition Rate
# ==========================================

overtime_rate = (
    pd.crosstab(
        df['OverTime'],
        df['Attrition'],
        normalize='index'
    ) * 100
)

print("\nOvertime Attrition Rate (%):")
print(overtime_rate.round(2))

ax = overtime_rate['Yes'].plot(
    kind='bar',
    figsize=(6,4)
)

plt.title('Attrition Rate by Overtime (%)')
plt.ylabel('Attrition Rate (%)')
plt.xlabel('Overtime')

for i, v in enumerate(overtime_rate['Yes']):
    ax.text(i, v + 0.5, f'{v:.1f}%', ha='center')

plt.tight_layout()
plt.savefig('overtime_attrition_rate.png')
plt.close()

# ==========================================
# Chart 4: Age Group Attrition Rate
# ==========================================

bins = [18, 25, 35, 45, 55, 65]

labels = [
    '18-25',
    '26-35',
    '36-45',
    '46-55',
    '56-65'
]

df['AgeGroup'] = pd.cut(
    df['Age'],
    bins=bins,
    labels=labels
)

age_rate = (
    pd.crosstab(
        df['AgeGroup'],
        df['Attrition'],
        normalize='index'
    ) * 100
)

print("\nAge Group Attrition Rate (%):")
print(age_rate.round(2))

ax = age_rate['Yes'].plot(
    kind='bar',
    figsize=(8,5)
)

plt.title('Attrition Rate by Age Group (%)')
plt.ylabel('Attrition Rate (%)')
plt.xlabel('Age Group')

for i, v in enumerate(age_rate['Yes']):
    ax.text(i, v + 0.5, f'{v:.1f}%', ha='center')

plt.tight_layout()
plt.savefig('age_attrition_rate.png')
plt.close()

# ==========================================
# Business Insights
# ==========================================

highest_dept = dept_rate['Yes'].idxmax()
highest_dept_rate = dept_rate['Yes'].max()

print("\n" + "=" * 50)
print("KEY BUSINESS INSIGHTS")
print("=" * 50)

print(f"\nOverall Attrition Rate: {overall_attrition_rate:.2f}%")

print(
    f"Highest Department Attrition: "
    f"{highest_dept} ({highest_dept_rate:.2f}%)"
)

print(
    f"Overtime Employee Attrition Rate: "
    f"{overtime_rate.loc['Yes','Yes']:.2f}%"
)

print(
    f"Non-Overtime Employee Attrition Rate: "
    f"{overtime_rate.loc['No','Yes']:.2f}%"
)

highest_age_group = age_rate['Yes'].idxmax()
highest_age_rate = age_rate['Yes'].max()

print(
    f"Highest Age Group Attrition: "
    f"{highest_age_group} ({highest_age_rate:.2f}%)"
)

print("\nAnalysis Complete!")
print("Charts saved successfully.")

print("\nGenerated Files:")
print("- attrition_distribution.png")
print("- department_attrition_rate.png")
print("- overtime_attrition_rate.png")
print("- age_attrition_rate.png")