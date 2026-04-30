"""
The data represents the average daily steps for a group of 15 participants in a fitness study over
a week for each participant:
Daily_Steps: 6532, 8741, 5403, 7829, 9126, 6087, 7324, 8560, 5972, 7645, 6891, 8102, 7456,
6213, 9034
Write a Python script to perform the following tasks:
1. Create an array from the given data. Then, sort this array in descending order. (3 marks)
2. Calculate the mean and standard deviation of the daily steps, rounding to the nearest whole
number. Display the results. (5 marks)
3. Determine the 25th, 50th (median), and 75th percentiles of the data. Display these results on
screen. (3 marks)
4. Find how many participants averaged more than 7500 steps daily and display this count on
screen.
"""
#Question 1
import numpy as np
steps = np.array ([6532, 8741, 5403, 7829, 9126, 6087,7324, 8560, 5972, 7645, 6891, 8102, 7456,6213,9034])
descending_order= np.sort(steps)[::-1]
print(descending_order)

#Question 2

mean= np.mean(steps)
standard_deviation= np.std(steps)
print({round(mean)})
print ({round(standard_deviation)})

#Question 3

percent_25= np.percentile(steps, 25)
median= np.median(steps)
percent_75= np.percentile(steps, 75)
print(f'The 25th percentile is : {percent_25}')
print (f'The Median is: {median}')
print(f'The 75th percentile is : {percent_75}')


#Question 4
percent_above= np.sum(steps >= 7500)
print(f'The number of participants that have more than 7500 steps: {percent_above}')
