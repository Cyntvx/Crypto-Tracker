import re
from crypto import Coin, Portfolio 


portfolio = Portfolio()
portfolio.load_from_csv("crypto.csv")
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
    
    if start not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Invalid option. Please select between 1 and 7")
        continue

    if start == "1":
        portfolio.view_portfolio()
    
    elif start == "2":
        coin_name = input("What is the coin name? ")
        if coin_name not in [coin.name for coin in portfolio.list_of_coins]:
            print("Coin already exists in portfolio")
            continue
        coin_ticker = input("What is the coin ticker? ")
        if coin_ticker== "":
            print("Input a ticker")
            continue
        try:
             coin_amount = float(input("What amount? "))
        except ValueError:
            print("Please enter a valid number")
            continue
        try:
            price_at_purchase = float(input("Price at purchase?"))
        except ValueError:
            print("Please enter a valid number")
            continue
        port = Coin(coin_name, coin_ticker, coin_amount, price_at_purchase, current_price=0)
        portfolio.add_coin(port)
        portfolio.refresh_prices()

    elif start == "3":
        coin_name = input("What is the coin name you want to remove? ")
        if coin_name  in [coin.name for coin in portfolio.list_of_coins]:
            print("Coin already exists in portfolio")
            continue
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
