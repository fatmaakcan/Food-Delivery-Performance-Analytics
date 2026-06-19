import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("data/food_delivery_analytics_cleaned.csv")

fig, axes=plt.subplots(2,2,figsize=(14,10))

axes[0,0].hist(df["delivery_time_minutes"],bins=30)
axes[0,0].set_title("Delivery Time Distribution")
axes[0,0].set_xlabel("Delivery Time")
axes[0,0].set_ylabel("Order Count")

rating=df["restaurant_rating"]

rating.plot(kind="hist",bins=[1,2,3,4,5],rwidth=0.6,ax=axes[0,1])
axes[0,1].set_title("Restaurant Ratings")
axes[0,1].set_xlabel("Ratings")
axes[0,1].set_ylabel("Restaurant Count")

axes[1,0].scatter(df["order_value"],df["delivery_time_minutes"],alpha=0.5)
axes[1,0].set_title("Order Value vs Delivery Time")
axes[1,0].set_xlabel("Order Value")
axes[1,0].set_ylabel("Delivery Time")
###
bins = [0, 18, 25, 35, 45, 60, 100]
labels = ["0-18", "19-25", "26-35", "36-45", "46-60", "60+"]
df["Age_Group"] = pd.cut(df["customer_age"], bins=bins, labels=labels)

raw_counts = df["Age_Group"].value_counts().sort_index()


bin_widths = [18, 7, 10, 10, 15, 40]

normalized_age_orders = raw_counts / bin_widths


normalized_age_orders.plot(kind="bar", ax=axes[1, 1])
axes[1, 1].set_title("Normalized Order Density by Age Group (Per Year)")
axes[1, 1].set_xlabel("Age Group")
axes[1, 1].set_ylabel("Order Density (Orders / Year Range)")


plt.tight_layout()
plt.savefig("dashboard_charts.png")
plt.show()