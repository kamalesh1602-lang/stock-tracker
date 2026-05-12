# ==========================================
# STOCK PORTFOLIO TRACKER
# Beginner Friendly Python Project
# ==========================================

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

# Lists to store portfolio details
portfolio = []

# Variable to store total investment
total_investment = 0

print("===================================")
print("     STOCK PORTFOLIO TRACKER")
print("===================================")

# Display available stocks
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Loop for adding multiple stocks
while True:

    # User input for stock name
    stock_name = input("\nEnter stock name: ").upper()

    # Check whether stock exists
    if stock_name in stock_prices:

        # User input for quantity
        quantity = int(input("Enter quantity: "))

        # Calculate investment
        price = stock_prices[stock_name]
        investment = price * quantity

        # Add to total investment
        total_investment += investment

        # Store details in list
        portfolio.append([
            stock_name,
            quantity,
            price,
            investment
        ])

        print("Stock added successfully!")

    else:
        print("Invalid stock name!")

    # Ask user to continue
    choice = input("\nDo you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

# ==========================================
# DISPLAY PORTFOLIO SUMMARY
# ==========================================

print("\n===================================")
print("       PORTFOLIO SUMMARY")
print("===================================")

for item in portfolio:
    print("\nStock Name :", item[0])
    print("Quantity   :", item[1])
    print("Price      : $", item[2])
    print("Investment : $", item[3])

print("\n-----------------------------------")
print("Total Investment Value: $", total_investment)

# ==========================================
# PROFIT / LOSS CALCULATION
# ==========================================

print("\n===================================")
print("      PROFIT / LOSS SECTION")
print("===================================")

current_value = float(input("Enter current portfolio value: $"))

profit_loss = current_value - total_investment

if profit_loss > 0:
    print("Profit : $", profit_loss)

elif profit_loss < 0:
    print("Loss : $", abs(profit_loss))

else:
    print("No Profit No Loss")

# ==========================================
# SAVE DETAILS TO FILE
# ==========================================

file = open("portfolio.txt", "w")

file.write("STOCK PORTFOLIO SUMMARY\n")
file.write("===========================\n")

for item in portfolio:
    file.write(
        f"\nStock: {item[0]}"
        f"\nQuantity: {item[1]}"
        f"\nPrice: ${item[2]}"
        f"\nInvestment: ${item[3]}\n"
    )

file.write("\n===========================\n")
file.write(f"Total Investment: ${total_investment}\n")

file.close()

print("\nPortfolio details saved to portfolio.txt")

print("\nThank You For Using Stock Portfolio Tracker!")