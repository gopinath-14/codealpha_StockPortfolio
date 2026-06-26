import csv

# Hardcoded stock prices
stock_prices = {"AAPL": 180, "TSLA": 250, "MSFT": 300, "GOOG": 2800, "AMZN": 3500}

print("Welcome to Stock Portfolio Tracker!")

portfolio_total = 0
results = []

# Ask how many stocks
count = int(input("How many different stocks do you want to enter? "))

# Loop through each stock
for i in range(count):
    name = input(f"Enter stock symbol {i+1}: ").upper()
    qty = int(input(f"Enter quantity for {name}: "))

    if name in stock_prices:
        total = stock_prices[name] * qty
        portfolio_total += total
        results.append([name, qty, total])
        print(f"✅ {name}: {qty} shares -> ${total}")
    else:
        print(f"❌ Stock {name} not found in dictionary.")

# Show total portfolio value
print("\n--- Portfolio Summary ---")
for symbol, qty, total in results:
    print(f"{symbol}: {qty} shares -> ${total}")
print(f"Total Portfolio Value: ${portfolio_total}")

# Save to TXT file
with open("portfolio.txt", "a") as f:
    f.write("\n--- New Portfolio Entry ---\n")
    for symbol, qty, total in results:
        f.write(f"{symbol}: {qty} shares -> ${total}\n")
    f.write(f"Total Portfolio Value: ${portfolio_total}\n")

# Save to CSV file
with open("portfolio.csv", "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Symbol", "Quantity", "Investment Value"])
    for symbol, qty, total in results:
        writer.writerow([symbol, qty, total])
    writer.writerow(["TOTAL", "", portfolio_total])
