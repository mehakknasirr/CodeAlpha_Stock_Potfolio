def stock_portfolio_tracker():
    # Hardcoded dictionary for stock prices as per task scope in image_2.png
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "MSFT": 420,
        "AMZN": 175,
        "GOOG": 150
    }
    
    portfolio = {}
    
    print("Welcome to the Stock Portfolio Tracker!")
    print("\nAvailable Stocks and their current prices:")
    for stock, price in stock_prices.items():
        print(f"- {stock}: ${price}")
        
    print("\n--- Start building your portfolio ---")
    
    while True:
        stock_name = input("\nEnter stock symbol to add (e.g., AAPL, TSLA) or type 'calculate' to see total: ").upper().strip()
        
        if stock_name == "CALCULATE":
            break
            
        if stock_name in stock_prices:
            try:
                quantity = int(input(f"Enter the quantity for {stock_name}: "))
                if quantity <= 0:
                    print("Please enter a quantity greater than 0.")
                    continue
                
                # Portfolio mein quantity add ya update karna
                if stock_name in portfolio:
                    portfolio[stock_name] += quantity
                else:
                    portfolio[stock_name] = quantity
                print(f"Added {quantity} shares of {stock_name} to your portfolio.")
            except ValueError:
                print("Invalid input! Please enter a valid number for quantity.")
        else:
            print("This stock is not available in our list. Please try again.")

    # Calculations and Display
    print("\n====== YOUR PORTFOLIO SUMMARY ======")
    total_investment = 0
    
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        stock_total = qty * price
        total_investment += stock_total
        print(f"{stock}: {qty} shares x ${price} = ${stock_total}")
        
    print("====================================")
    print(f"Total Portfolio Investment Value: ${total_investment}")
    print("====================================")

# Run the tracker
stock_portfolio_tracker()