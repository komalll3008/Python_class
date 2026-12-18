import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("sales.csv")

print(df)

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print(df)

# Create category based on price
df["Price_Category"] = df["Price"].apply(
    lambda x: "premium" if x > 100
    else "medium" if x >= 30
    else "budget"
)

print(df[["Product", "Price", "Price_Category"]])

# Calculate discount and discounted price
# 10% discount on all products

df["Discount"] = df["Price"] * 0.10
df["Disc_Price"] = df["Price"] - df["Discount"]

print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])

# Discount according to product category

disc_rates = {
    "Electronics": 0.10,
    "Furniture": 0.15,
    "Office Supplies": 0.15,
    "Stationery": 0.08
}

df["Discount_Rate"] = df["Category"].map(disc_rates)

df["Final_Price"] = df["Price"] * (1 - df["Discount_Rate"])

print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])

# Display complete dataframe
print(df)

# Overall sales summary

print("Total revenue:", df["Revenue"].sum())
print("Total quantity sold:", df["Quantity"].sum())
print("Average revenue per order:", df["Revenue"].mean())
print("Highest order revenue:", df["Revenue"].max())
print("Lowest order revenue:", df["Revenue"].min())
print("Total orders:", df["OrderID"].count())

# Concatenating DataFrames

group1 = pd.DataFrame({
    "Name": ["swara", "bharat"],
    "Marks": [85, 78]
})

group2 = pd.DataFrame({
    "Name": ["charu", "dev"],
    "Marks": [65, 95]
})

combined = pd.concat(
    [group1, group2],
    ignore_index=True
)

print(combined)

# Merging two DataFrames

students = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Name": ["ashish", "charu", "dev"]
})

marks = pd.DataFrame({
    "Rno": [101, 102, 103],
    "Python": [75, 88, 67],
    "DSA": [87, 84, 96]
})

result = pd.merge(
    students,
    marks,
    on="Rno"
)

print(result)

# Outer join

r3 = pd.merge(
    students,
    marks,
    on="Rno",
    how="outer"
)

print(r3)

# Date and Time Data

sensor_data = pd.DataFrame({
    "Date": [
        "2026-12-01 9:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 9:00",
        "2026-12-02 10:00"
    ],
    "temperature": [30, 31, 29, 31, 25],
    "humidity": [65, 60, 58, 63, 61]
})

sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])

print(sensor_data)

# Extract date components

sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Hour"] = sensor_data["Date"].dt.hour
sensor_data["Month"] = sensor_data["Date"].dt.month
sensor_data["Year"] = sensor_data["Date"].dt.year

print(sensor_data)

# Daily average temperature

sensor_data["Date"] = sensor_data["Date"].dt.date

daily_avg = sensor_data.groupby("Date")["temperature"].mean()

print(daily_avg)

# Daily average humidity

daily_humidity = sensor_data.groupby("Date")["humidity"].mean()

print(daily_humidity)

# Bar chart - Product revenue

df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product wise Revenue"
)

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()