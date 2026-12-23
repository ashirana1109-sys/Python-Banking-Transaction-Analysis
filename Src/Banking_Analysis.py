import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os

# Load Dataset
df = pd.read_csv("data/Banking_Transaction_Data.csv")

# Dataset Overview
print("Total Transactions:", len(df))
print("Total Transaction Amount:", df["Amount"].sum())
print("Average Transaction Amount:", round(df["Amount"].mean(), 2))

# Transaction Status
print("\nTransaction Status:")
print(df["Transaction_Status"].value_counts())

# Payment Method Analysis
print("\nPayment Method Analysis:")
print(df.groupby("Payment_Method")["Amount"].sum())

# City-wise Analysis
print("\nCity-wise Transaction Analysis:")
print(df.groupby("City")["Amount"].sum())

# Failed Transactions
failed = df[df["Transaction_Status"] == "Failed"]

print("\nTotal Failed Transactions:", len(failed))

# SQL Database
conn = sqlite3.connect("data/banking_database.db")

df.to_sql(
    "banking_transactions",
    conn,
    if_exists="replace",
    index=False
)

query = """
SELECT City, COUNT(*) AS Total_Transactions,
SUM(Amount) AS Total_Amount
FROM banking_transactions
GROUP BY City
ORDER BY Total_Amount DESC;
"""

print("\nSQL City-wise Analysis:")
print(pd.read_sql_query(query, conn))

conn.close()

# Dashboard
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

sns.countplot(data=df, x="Transaction_Status", ax=axes[0, 0])
axes[0, 0].set_title("Transaction Status")

sns.countplot(data=df, x="Payment_Method", ax=axes[0, 1])
axes[0, 1].set_title("Payment Method")
axes[0, 1].tick_params(axis="x", rotation=20)

sns.countplot(data=df, x="Transaction_Type", ax=axes[1, 0])
axes[1, 0].set_title("Transaction Type")

city_amount = df.groupby("City")["Amount"].sum()

sns.barplot(x=city_amount.index, y=city_amount.values, ax=axes[1, 1])
axes[1, 1].set_title("City-wise Transaction Amount")

plt.suptitle("BANKING TRANSACTION ANALYTICS DASHBOARD")

plt.tight_layout()

os.makedirs("images", exist_ok=True)

plt.savefig(
    "images/Banking_Analytics_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()