import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


sectors = {
    'Mining': {'small': 3 , 'medium': 8, 'Large': 30, 'Total': 41},
    'Financial': {'small':9, 'medium': 21, 'Large': 42, 'Total' : 72},
    'Service': {'small':10, 'medium':6, 'Large':8, 'Total':24},
    'Retail': {'small':14, 'medium':13, 'Large':6, 'Total':33},
    'Totals':{'small':36, 'medium':48 , 'Large':86, 'Total':170}
}
#Question A
small_ser = sectors ['Service']['small']
total = sectors['Totals']['Total']
probability = small_ser/total
print(probability)

#Question B
small_comp= sectors['Totals']['small']
medium_comp= sectors['Totals']['medium']
prob_sm= (small_comp/medium_comp)/ total
print(prob_sm)

#Question C
service_comp= sectors['Service']['Total']
small_comp= sectors['Totals']['small']
small_service= sectors['Service']['Small']

prob_small_or_service=(small_comp + service_comp - small_service)/total
print(prob_small_or_service)

#Question D
medium_retail= sectors['Retail']['medium']
total_medium=sectors['Totals']['medium']
prob_retail= medium_retail/total_medium
print(prob_retail)

#Question E

small_retail= sectors['Retail']['small']
prob_small= small_retail/total
print(prob_small)
