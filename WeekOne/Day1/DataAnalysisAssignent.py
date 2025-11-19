import pandas as pd
import matplotlib.pyplot as plt

def generate_analytics(data_json):
    df = pd.DataFrame(data_json)

    # Calculate total revenue by category
    # Challenge1: Select only relevant columns for total revenue calculation
    revenue_df = df[["Category", "Purchase Amount (USD)"]]   # select relevant columns only
    total_revenue = df.groupby("Category")[("Purchase Amount (USD)")].sum()
    plt.figure(figsize=(8, 6))
    total_revenue.plot(kind="bar", color="orange")
    plt.title("Total Revenue by Category")
    plt.ylabel("Total Revenue (USD)")
    plt.xlabel("Category")
    plt.tight_layout()
    plt.show()

    # Calculate average order value by category
    # Challenge2: Select Purchase Amount and Category columns
    aov_df = df[["Category", "Purchase Amount (USD)"]]
    avg_order_value = df.groupby("Category")["Purchase Amount (USD)"].mean()
    plt.figure(figsize=(8, 6))
    avg_order_value.plot(kind="bar", color="green")
    plt.title("Average Order Value by Category")
    plt.ylabel("Average Order Value (USD)")
    plt.xlabel("Category")
    plt.tight_layout()
    plt.show()

    # Calculate units sold by category
    # Challenge3: Assign 1 as a unit count for each purchase
    df["Units_Sold"] = 1
    units_sold = df.groupby("Category")["Units Sold"].sum() if "Units Sold" in df.columns else df.assign(Units_Sold=1).groupby("Category")["Units_Sold"].sum()
    plt.figure(figsize=(8, 6))
    units_sold.plot(kind="bar", color="purple")
    plt.title("Units Sold by Category")
    plt.ylabel("Units Sold")
    plt.xlabel("Category")
    plt.tight_layout()
    plt.show()

    # Calculate return rate by category
    # Challenge4: Calculate return rate as ratio of returns to total purchases per category
    # Fill here ...
    if "Return Status" in df.columns:
        returns = df[df["Return Status"] == "Returned"].groupby("Category")["Customer ID"].count()
        total = df.groupby("Category")["Customer ID"].count()
        return_rate = returns / total
    else:
        return_rate = pd.Series(0, index=df["Category"].unique())  # No return data; rate 0
    plt.figure(figsize=(8, 6))
    return_rate.plot(kind="bar", color="red")
    plt.title("Return Rate by Category")
    plt.ylabel("Return Rate")
    plt.xlabel("Category")
    plt.tight_layout()
    plt.show()

# Sample call
# generate_analytics([{"Customer ID": 1, "Age": 55, "Gender": "Male", "Item Purchased": "Blouse", "Category": "Clothing", "Purchase Amount (USD)": 53, "Location": "Kentucky", "Size": "L", "Color": "Gray", "Season": "Winter", "Review Rating": 3.1, "Subscription Status": "Yes", "Shipping Type": "Express", "Discount Applied": "Yes", "Promo Code Used": "Yes", "Previous Purchases": 14, "Payment Method": "Venmo", "Frequency of Purchases": "Fortnightly"}])