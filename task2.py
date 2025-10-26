# Hardcoded stock prices (dictionary)
stock_prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 310}

portfolio = {}   # To store stock names and quantities
total_investment = 0

# User input
while True:
    stock = input("Enter stock symbol (or type 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = quantity
        total_investment += stock_prices[stock] * quantity
    else:
        print("⚠️ Stock not found in the price list.")

# Display result
print("\n📊 Your Portfolio:")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print(f"\n💰 Total Investment: ${total_investment}")

# Save result in a .txt file
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("📊 Your Portfolio:\n")
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n")
    file.write(f"\n💰 Total Investment: ${total_investment}\n")

print("\n✅ Results saved in 'portfolio.txt'")
