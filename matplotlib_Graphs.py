import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
x=[2019,2020,2021,2022,2023]
y1=[120,110,130,125,140]
y2=[95,100,110,115,120]
y3=[55,65,70,75,80]
y4=[80,85,75,90,95]
plt.title("Sales")
plt.xlabel("Years")
plt.ylabel("Sales in Thousand of Dollars")
plt.bar(x, y1, color='pink', label='Fiction')
plt.bar(x, y2, bottom=y1, color='green', label='Non-Fiction')
plt.bar(x, y3, bottom=np.array(y1) + np.array(y2), color='blue', label='Childrens Books' )
plt.bar(x, y4, bottom=np.array(y1) + np.array(y2) + np.array(y3), color='red', label='Textbooks')

plt.legend()
plt.show()

