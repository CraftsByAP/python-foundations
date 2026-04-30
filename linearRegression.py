
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression


experience = np.array([1, 2, 3, 5, 7, 8, 10, 12, 15, 18]).reshape(-1, 1)
education = np.array([0, 0, 1, 1, 0, 2, 1, 2, 1, 2])
salary = np.array([50, 55, 65, 75, 80, 95, 90, 105, 110, 125])


colors = ['blue', 'green', 'red']  # For Bachelor's, Master's, and PhD
plt.figure(figsize=(10, 6))
for level in range(3):
    plt.scatter(experience[education == level], salary[education == level],
                color=colors[level], label=f"Education Level {level}", s=100)


for level in range(3):
    # Filter data for the specific education level
    exp_level = experience[education == level]
    sal_level = salary[education == level]


    model = LinearRegression().fit(exp_level, sal_level)


    plt.plot(exp_level, model.predict(exp_level), color=colors[level], label=f"Best Fit: Education {level}")

plt.title("Salary vs Years of Experience for Software Engineers")
plt.xlabel("Years of Experience")
plt.ylabel("Salary (in thousands of USD)")
plt.legend()
plt.grid(True)
plt.show()


X = np.hstack([experience, education.reshape(-1, 1)])
model = LinearRegression().fit(X, salary)

coefficients = model.coef_
intercept = model.intercept_
print("Coefficients (Experience, Education):", coefficients)
print("Intercept:", intercept)


X_pred = np.array([[6, 0], [9, 2]])  # (6 years, Bachelor's), (9 years, PhD)
predicted_salaries = model.predict(X_pred)
print("Predicted salary for 6 years experience, Bachelor's:", predicted_salaries[0])
print("Predicted salary for 9 years experience, PhD:", predicted_salaries[1])
plt.figure(figsize=(10, 6))


for level in range(3):
    plt.scatter(experience[education == level], salary[education == level],
                color=colors[level], label=f"Education Level {level}", s=100)


for level in range(3):
    exp_level = experience[education == level]
    sal_level = salary[education == level]

    model = LinearRegression().fit(exp_level, sal_level)
    plt.plot(exp_level, model.predict(exp_level), color=colors[level], label=f"Best Fit: Education {level}")


plt.scatter([6], [predicted_salaries[0]], color='green', marker='x', s=200, label='Predicted: 6 years, Bachelor')
plt.scatter([9], [predicted_salaries[1]], color='red', marker='x', s=200, label='Predicted: 9 years, PhD')

plt.title("Salary vs Years of Experience for Software Engineers")
plt.xlabel("Years of Experience")
plt.ylabel("Salary (in thousands of USD)")
plt.legend()
plt.grid(True)
plt.show()
