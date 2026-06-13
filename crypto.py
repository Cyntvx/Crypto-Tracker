from os import remove
import os

import yfinance as yf
import csv


class Coin():
    def __init__(self, name, ticker, amount, purchase_price, current_price=0):
        self.name = name
        self.ticker = ticker
        self.__amount = amount
        self.__purchase_price = purchase_price
        self.current_price = current_price

    def get_amount(self):
        return self.__amount

    def get_purchase_price(self):
        return self.__purchase_price

    def update_price(self):
        # Yahoo Finance needs crypto tickers in BTC-USD format
        data = yf.download(self.ticker if self.ticker.endswith("-USD") else self.ticker + "-USD", period="1d", interval="1m", progress=False)
        if not data.empty:
            self.current_price = round(float(data["Close"].iloc[-1]), 2)
        else:
            print(f"Could not fetch price for {self.ticker}")

    def get_current_value(self):
        return self.__amount * self.current_price
    
    def get_profit_loss(self):
       return (self.get_current_value() - (self.__amount * self.__purchase_price))
    
    def get_profit_loss_percent(self):
        invest = self.__amount * self.__purchase_price
        return round((self.get_profit_loss () / invest) * 100, 2)
    
    def display(self):
        print(f"{self.name} ({self.ticker}) | Owned: {self.__amount} | Purchase Price: ${self.__purchase_price} | Current Price: ${self.current_price} | Current Value: ${self.get_current_value()} | P/L: ${self.get_profit_loss()} ({self.get_profit_loss_percent()}%)")



class Portfolio():
    def __init__(self):
        self.list_of_coins = []

    def add_coin(self, coin):
        self.list_of_coins.append(coin)

    def remove_coin(self, coin):
        for coin1 in self.list_of_coins:
            if coin1.name == coin:
                self.list_of_coins.remove(coin)

    def refresh_prices(self):
        for coin in self.list_of_coins:
            coin.update_price()

    def view_portfolio(self):
        print("Portfolio Overview:")
        for coin in self.list_of_coins:
            coin.display()

    def get_summary(self):
        total_value = sum(coin.get_current_value() for coin in self.list_of_coins)
        total_profit_loss = sum(coin.get_profit_loss() for coin in self.list_of_coins)
        total_investment = sum(coin._Coin__amount for coin in self.list_of_coins)
        print(f"Total Portfolio Value: ${total_value} | Total P/L: ${total_profit_loss} | Total Investment: ${total_investment}")

    def save_to_csv(self, filename):
        with open(filename, "w", newline="") as f:
            fieldnames = ["Name", "Ticker", "Amount", "Purchase Price", "Current Price"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for coin in self.list_of_coins:
                writer.writerow({
                    "Name": coin.name,
                    "Ticker": coin.ticker,
                    "Amount": coin._Coin__amount,
                    "Purchase Price": coin._Coin__purchase_price,
                    "Current Price": coin.current_price
                })

    def load_from_csv(self, filename):
        if os.path.exists(filename):
            with open(filename, "r") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    coin = Coin(
                        name=row["Name"],
                        ticker=row["Ticker"],
                        amount=float(row["Amount"]),
                        purchase_price=float(row["Purchase Price"]),
                        current_price=float(row["Current Price"])
                    )
                    self.add_coin(coin)


if __name__ == "__main__":
    portfolio = Portfolio()
    portfolio.load_from_csv("portfolio.csv")
    portfolio.refresh_prices()
    portfolio.view_portfolio()
    portfolio.get_summary()
    portfolio.save_to_csv("portfolio.csv")