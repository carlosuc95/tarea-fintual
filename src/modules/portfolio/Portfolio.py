from typing import Mapping

class Stock:
    def __init__(self, symbol, shares):
        self.symbol = symbol
        self.shares = shares
        self.price = self.current_price()

    def current_price(self):
        self.price = MockData.get_stock_price(self.symbol)
        return self.price

    def __repr__(self):
        return f"Stock(symbol={self.symbol}, shares={self.shares}, price={self.price})"

class Portfolio:
  def __init__(self, stocks: list[Stock], allocated_stocks: Mapping[str, str]):
        self.stocks = stocks
        self.allocated_stocks = allocated_stocks
  
  def rebalance(self):
        total_value = self.total_value()
        orders: list[Order] = []
        for stock in self.stocks:
            target_value = total_value * self.percentage_to_float(self.allocated_stocks[stock.symbol])
            current_value = stock.current_price() * stock.shares
            if current_value < target_value and stock.current_price() > 0:
                shares_to_buy = (target_value - current_value) / stock.current_price()
                stock.shares += shares_to_buy
                orders.append(Order(stock.symbol, shares_to_buy, "buy"))
            elif current_value > target_value and stock.current_price() > 0:
                shares_to_sell = (current_value - target_value) / stock.current_price()
                stock.shares -= shares_to_sell
                orders.append(Order(stock.symbol, -shares_to_sell, "sell"))
        return orders
  
  def percentage_to_float(self, percentage: str) -> float:
        return float(percentage.strip('%')) / 100.0
  
  def total_value(self):
        return sum(stock.current_price() * stock.shares for stock in self.stocks)
  
  def __repr__(self):
        return f"Portfolio(stocks={self.stocks}, allocated_stocks={self.allocated_stocks})"

class Order:
    def __init__(self, symbol, shares, type):
        self.symbol = symbol
        self.shares = shares
        self.type = type

    def __repr__(self):
        return f"Order(symbol={self.symbol}, shares={self.shares}, type={self.type})"

class MockData:
    def get_stocks_by_id(run_id):
        mock_data = {
            "11111111": {
                "AAPL": 5,
                "GOOGL": 10
            },
        }
        return mock_data.get(run_id, {})
    
    def get_stock_price(symbol):
        mock_prices = {
            "AAPL": 100.0,
            "GOOGL": 50.0
        }
        return mock_prices.get(symbol, 0.0)