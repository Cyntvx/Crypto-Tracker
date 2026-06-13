from crypto import Coin, Portfolio 


portfolio = Portfolio()
portfolio.load_from_csv()
portfolio.refresh_prices()

while True:

    print("\nWelcome to the Crypto Portfolio Tracker!")
    print("1. View Portfolio")
    print("2. Add Coin")
    print("3. Remove Coin")    
    print("4. Refresh Prices")
    print("5. View Summary")
    print("6. Save Portfolio")
    print("7. Exit")

    start = input("Please select an option: ")

    if start == "1":
        portfolio.view_portfolio()
    
    elif start == "2":
        coin_name = input("What is the coin name? ")
        coin_ticker = input("What is the coin ticker? ")
        coin_amount = float(input("what amount? "))
        price_at_purchase = float(input("Price of the coin at purchase? "))
        port = Coin(coin_name, coin_ticker, coin_amount, price_at_purchase, current_price=0)
        portfolio.add_coin(port)
        portfolio.refresh_prices()

    elif start == "3":
        coin_name = input("What is the coin name you want to remove? ")
        portfolio.remove_coin(coin_name)
    
    elif start == "4":
        portfolio.refresh_prices()

    elif start == "5":
        portfolio.get_summary()

    elif start == "6":
        portfolio.save_to_csv("crypto1.csv")

    elif start == "7":
        print("Thank you for using the Crypto Portfolio Tracker. Goodbye!")
        break
