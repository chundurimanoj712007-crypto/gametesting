2
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170,
    "MSFT": 420
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")
print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Number of stocks
n = int(input("\nHow many stocks do you want to add? "))

# Get user input
for i in range(n):
    stock = input("\nEnter stock name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        portfolio[stock] = quantity
        investment = stock_prices[stock] * quantity
        total_investment += investment

        print("Investment in", stock, "=", "$", investment)
    else:
        print("Stock not available!")

print("\n===== YOUR PORTFOLIO =====")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "-", quantity, "shares - $", value)

print("\nTotal Investment Value: $", total_investment)

# Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO\n")
    file.write("====================\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock} - {quantity} shares - ${value}\n")

    file.write("====================\n")
    file.write(f"Total Investment: ${total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt")