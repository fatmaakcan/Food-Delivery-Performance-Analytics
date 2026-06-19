import pandas as pd

df = pd.read_csv("data/food_delivery_analytics_cleaned.csv")
# print(df.head())
# print(df.info())

# print(df.isnull().sum()) #Eksik veriler kontrol edildi.
# df=df.dropna() #Boş satırlar çıkarıldı.

# print(df.describe())
print("--- Delivery Time Analysis ---")
print(f"Average delivery time: {df['delivery_time_minutes'].mean():.2f} minutes")
print(f"Lowest delivery time: {df['delivery_time_minutes'].min():.2f} minutes")

print("\n--- Order Amount Analysis ---")
print(f"Average delivery cost: {df['order_value'].mean():.2f} $")
print(f"Highest order amount: {df['order_value'].max():.2f} $")

print("\n--- Standard Deviation ---")
print("Standard deviation of delivery times:", df['delivery_time_minutes'].std())

print("\n--- Delayed Order Rate ---")
average_delivery_time=df["delivery_time_minutes"].mean()
df["is_delayed"]=df["delivery_time_minutes"]>average_delivery_time
delay_rate=df["is_delayed"].mean()*100
print(f"Delayed Order Rate:{delay_rate:.2f}%")

