stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

print("Available Stocks:")
print("AAPL =", stocks["AAPL"])
print("TSLA =", stocks["TSLA"])
print("GOOG =", stocks["GOOG"])

stock = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock in stocks:
    total = stocks[stock] * quantity
    print("Total Investment Value =", total)
else:
    print("Stock not found!")
