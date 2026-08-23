import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = pd.read_csv("dataset.csv")


print("Dataset:")
print(data)


print("\nBasic Information:")
data.info()


average_salary = data["Salary"].mean()
print("\nAverage Salary:", average_salary)


print("\nStatistical Summary:")
print(data.describe())



plt.figure(figsize=(8, 5))
plt.bar(data["Name"], data["Salary"])
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.title("Employee Salary")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()



plt.figure(figsize=(8, 5))
plt.scatter(data["Experience"], data["Salary"])
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.title("Experience vs Salary")
plt.tight_layout()
plt.show()



plt.figure(figsize=(8, 5))

numeric_data = data[["Age", "Salary", "Experience"]]
correlation = numeric_data.corr()

sns.heatmap(correlation, annot=True, cmap="coolwarm")

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()







print("\nInsights and Observations:")

print("1. Anjali has the highest salary, while Amit has one of the lower salaries.")
print("2. The scatter plot shows that salary generally increases as experience increases.")
print("3. Employees with more experience tend to have higher salaries.")
print("4. The heatmap helps identify relationships between Age, Salary, and Experience.")
print("5. Salary and Experience have a positive correlation in this dataset.")