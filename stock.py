stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}
portfolio = {}
total_investment = 0
print("===== STOCK PORTFOLIO TRACKER =====")
n = int(input("How many different stocks do you want to enter? "))
for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()
    if stock_name not in stock_prices:
        print("Stock not available in our database!")
        continue
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Quantity must be greater than zero!")
        continue
    price = stock_prices[stock_name]
    investment = price * quantity
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    total_investment += investment
    print("Stock Price:", price)
    print("Investment Value:", investment)
print("\n===== YOUR STOCK PORTFOLIO =====")
for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "| Quantity:", quantity,
          "| Price:", stock_prices[stock],
          "| Total:", value)
print("\nTotal Investment Value:", total_investment)
with open("portfolio.txt", "w") as file:
    file.write("===== STOCK PORTFOLIO =====\n")
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock} | Quantity: {quantity} | "
            f"Price: {stock_prices[stock]} | Total: {value}\n"
        )
    file.write(
        f"\nTotal Investment Value: {total_investment}"
    )
print("\nPortfolio saved successfully in portfolio.txt")
print("\n===== THANK YOU =====")
