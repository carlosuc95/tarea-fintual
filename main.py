from src.modules.portfolio.Portfolio import Portfolio, Stock, MockData

def main():
    response = MockData.get_stocks_by_id("11111111")
    my_stocks = [Stock(symbol, shares) for symbol, shares in response.items()]
    allocated_stocks = {"AAPL": "60%", "GOOGL": "40%"}    
    portfolio = Portfolio(my_stocks, allocated_stocks)

    print_balanced_portfolio(portfolio)

def print_balanced_portfolio(portfolio):
    print("\nPortafolio Inicial")
    print("------------------")
    for stock in portfolio.stocks:
        print(f"{stock.symbol}: {stock.shares} acciones a ${stock.price:.2f} cada accion, total: ${stock.shares * stock.price:.2f}")
    print(f"Total: ${portfolio.total_value():.2f}")

    print("\nRebalanceando portafolio\n")
    print("Según las siguientes asignaciones:")
    for symbol, percentage in portfolio.allocated_stocks.items():
        print(f"  - {symbol}: {percentage}")
    rebalanced_orders = portfolio.rebalance()
    print("\nSe deben realizar las siguientes operaciones:")
    for order in rebalanced_orders:
        print(f"  - {order.type.upper()}: {abs(order.shares)} acciones de {order.symbol}")

    print("\nPortafolio Final")
    print("-----------------")
    for stock in portfolio.stocks:
        print(f"{stock.symbol}: {stock.shares} acciones a ${stock.price:.2f} cada accion, total: ${stock.shares * stock.price:.2f}")
    print(f"Total: ${portfolio.total_value():.2f}\n")

if __name__ == "__main__":
    main()
