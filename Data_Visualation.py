#Question 1
#Task 1
import pandas as pd
import matplotlib
matplotlib.use('TkAgg') #My Matplotlib backend does not work well so I use this code to use a proper backend for GUI display.
import matplotlib.pyplot as plt

order = pd.read_csv("olist_orders_dataset.csv") #all my datasets are moved to the actual PyCharm file. That is why the pathway is not used but rather the datasets name.
item_order= pd.read_csv("olist_order_items_dataset.csv")

print(order.info())
print(order.head())
print(item_order.info())
print(item_order.head())
#The Key column (the column both datasets has) is 'order_id'.
# This will be used to merge the datasets.
combined_orders_dataset= pd.merge(order, item_order, how='inner',on='order_id')
print(combined_orders_dataset.info())
#printing using info() will allow us to see whether all columns in both csv files are merged.

#Task 2
#order_delivered_customer_date
#order_purchase_timestamp

combined_orders_dataset['order_delivered_customer_date'] = pd.to_datetime(combined_orders_dataset['order_delivered_customer_date'])
combined_orders_dataset['order_purchase_timestamp']= pd.to_datetime(combined_orders_dataset['order_purchase_timestamp'])
combined_orders_dataset['days_to_be_delivered']= (combined_orders_dataset['order_delivered_customer_date']-combined_orders_dataset['order_purchase_timestamp']).dt.days
print(combined_orders_dataset['days_to_be_delivered'])

#Graph :Histogram

plt.style.use('ggplot') #plot style to give light gridlines and background.(matplotlib.org)
bins = range(0,50,1)
plt.rcParams['font.family']= 'Times New Roman'
plt.figure(figsize=(10,6))
plt.hist(combined_orders_dataset['days_to_be_delivered'].dropna(),bins=bins,color='violet', edgecolor='black',align= 'mid')
plt.xlabel("Amount of Days to Deliver",fontsize=12)
plt.ylabel("Frequency of Deliveries ",fontsize=12)
plt.title("Distribution of Delivery Times",fontsize=16,fontweight='bold')
plt.tight_layout()
plt.show()

#Task3
most_sold_products= combined_orders_dataset['product_id'].value_counts().head(10)
most_sold_products.plot(kind='bar', color="#4B008280", edgecolor='black')
plt.style.use('ggplot')
plt.rcParams['font.family']= 'Times New Roman'
plt.xlabel("Product ID",fontsize=12)
plt.ylabel("Number of Items Sold",fontsize=12)
plt.title('Top 10 of the Most Sold Products',fontweight='bold',fontsize=16, )
plt.tight_layout()
plt.show()

#Certain products may be more popular due to the demand in the market. For example, everyone uses a spoon
#and therefore everyone would need a spoon , so that means more spoons will be bought. This information can be used
# in marketing strategies to allow a company better access to it target market and knowing how much stock it would need to
# be able to supply customers efficiently.

#Task4
combined_orders_dataset['revenue']= combined_orders_dataset['price']+combined_orders_dataset['freight_value'] #column 11 and 12 in the combined dataset.
sellers_top_10= combined_orders_dataset.groupby('seller_id')['revenue'].sum().sort_values(ascending=False).head(10)
print(sellers_top_10)
sellers_top_10.plot(color='blueviolet',kind='bar', edgecolor='black')
plt.style.use('ggplot')
plt.rcParams['font.family']= 'Times New Roman'
plt.xlabel("Seller ID",fontsize=12)
plt.ylabel("Total Amount of Revenue (R)",fontsize=12)
plt.title("Top 10 Sellers by Revenue",fontsize=16, fontweight='bold')
plt.xticks(rotation= 45)
plt.grid()
plt.tight_layout()
plt.show()

#Task5

combined_orders_dataset['order_month'] = combined_orders_dataset['order_purchase_timestamp'].dt.to_period('M')
combined_orders_dataset['revenue'] = combined_orders_dataset['price'] + combined_orders_dataset['freight_value']
monthly_rev=combined_orders_dataset.groupby('order_month')['revenue'].sum()
monthly_rev.plot(kind='line',marker='x',color= '#4B008280')
plt.style.use('ggplot')
plt.rcParams['font.family']= 'Times New Roman'
plt.xlabel('Month',fontsize=12)
plt.ylabel('Revenue (R)',fontsize=12)
plt.title('Monthly Revenue Trend',fontsize=16, fontweight='bold')
plt.grid()
plt.tight_layout()
plt.show()









