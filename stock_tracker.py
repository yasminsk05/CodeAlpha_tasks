import datetime

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 135,
    "META": 600
}

portfolio = []
total_investment = 0

print("=" * 50)
print("          STOCK PORTFOLIO TRACKER")
print("=" * 50)

while True:

    print("\n1. Add a stored stock")
    print("2. Add a new stock")
    print("3. Finish and view portfolio")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\nAvailable Stocks:")
        for stock, price in stock_prices.items():
            print(f"{stock} - {price}")

        stock = input("\nEnter stock symbol: ").upper()

        if stock not in stock_prices:
            print("Stock not found in stored list!")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero!")
                continue

        except ValueError:
            print("Please enter a valid quantity!")
            continue

        price = stock_prices[stock]

    elif choice == "2":

        stock = input("\nEnter new stock name: ").upper()

        if not stock.strip():
            print("Stock name cannot be empty!")
            continue

        try:
            price = float(input("Enter stock price: "))
            quantity = int(input("Enter quantity: "))

            if price <= 0 or quantity <= 0:
                print("Price and quantity must be greater than zero!")
                continue

        except ValueError:
            print("Please enter valid numeric values!")
            continue

    elif choice == "3":
        break

    else:
        print("Invalid choice! Try again.")
        continue

    investment = price * quantity
    total_investment += investment

    portfolio.append({
        "stock": stock,
        "price": price,
        "quantity": quantity,
        "investment": investment
    })

    print(f"{stock} added successfully!")
    print(f"Investment: {investment:.2f}")


# Display portfolio
if portfolio:

    print("\n" + "=" * 65)
    print("                  PORTFOLIO SUMMARY")
    print("=" * 65)

    print(f"{'STOCK':<12}{'PRICE':<12}{'QUANTITY':<12}{'INVESTMENT':<15}")
    print("-" * 65)

    for item in portfolio:
        print(
            f"{item['stock']:<12}"
            f"{item['price']:<12.2f}"
            f"{item['quantity']:<12}"
            f"{item['investment']:<15.2f}"
        )

    print("-" * 65)
    print(f"TOTAL INVESTMENT: {total_investment:.2f}")

    # Save report
    date = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    with open("investment_report.txt", "w") as file:

        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 40 + "\n")
        file.write(f"Date: {date}\n\n")

        for item in portfolio:
            file.write(
                f"{item['stock']} | "
                f"Price: {item['price']} | "
                f"Quantity: {item['quantity']} | "
                f"Investment: {item['investment']}\n"
            )

        file.write("\n")
        file.write(f"Total Investment: {total_investment:.2f}\n")

    print("\nInvestment report saved successfully!")

else:
    print("\nNo stocks were added.")


