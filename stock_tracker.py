# Stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 200,
    "MSFT": 300
}

total_investment = 0

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(stock, "-", price)

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Investment for", stock_name, "=", investment)
    else:
        print("Stock not found!")

print("\nTotal Portfolio Value =", total_investment)