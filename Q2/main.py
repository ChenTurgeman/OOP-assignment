'''סעיף א ''' 
class Security:
    def __init__(self, name, symbol, current_price):
        self.name = name 
        self.symbol = symbol
        self.current_price = current_price
    
    def show_details(self):
        print(f"Security Name is: {self.name}, Symbol: {self.symbol}, Current Price is: {self.current_price}")

''' סעיף ב '''
class Stock(Security):
    def __init__(self, name, symbol, current_price, dividend_yield):
        super().__init__(name, symbol, current_price)
        self.dividend_yield = dividend_yield

    def calculating_dividend_payment(self):
        payment = self.current_price * self.dividend_yield
        print(f"Dividend Payment: {round(payment, 2)}")

class Bond(Security):
    def __init__(self, name, symbol, current_price, interest_rate):
        super().__init__(name, symbol, current_price)
        self.interest_rate = interest_rate

    def printing_interest(self):
        print(f"This bond pays {round(self.interest_rate * 100, 2)}% interest per year.")

class Option(Security):
    def __init__(self, name, symbol, current_price, strike_price):
        super().__init__(name, symbol, current_price)
        self.strike_price = strike_price

    def check_profitability(self):
        if self.current_price > self.strike_price:
            print("Status: Profitable to exercise")
        else:
            print("Status: Not profitable")

''' סעיף ג '''
print("___ Security Management System ___")

print("\n--- 1. Create a share (data from the user)")
stock_name = input("Enter stock name: ")
stock_symbol = input("Enter symbol: ")
stock_price = float(input("Enter price: "))
stock_yield = float(input("Enter dividend yield (e.g. 0.05): "))

my_stock = Stock(stock_name, stock_symbol, stock_price, stock_yield)
print("\n --- Stock Result ---")
my_stock.show_details()
my_stock.calculating_dividend_payment()

print("\n-------------------")
print("--- 2. Create a BOND ---")
bond_name = input("Enter bond name: ")
bond_symbol = input("Enter symbol: ")
bond_price = float(input("Enter price: "))
bond_rate = float(input("Enter interest rate (e.g 0.04): "))

my_bond = Bond(bond_name, bond_symbol, bond_price, bond_rate)
print("\n--- Bond Result ---")
my_bond.show_details()
my_bond.printing_interest()

print("\n-------------------")
print("--- 3. Create an OPTION ---")
option_name = input("Enter option name: ")
option_symbol = input("Enter symbol: ")
option_price = float(input("Enter current market price: "))
option_strike = float(input("Enter strike price: "))

my_option = Option(option_name, option_symbol, option_price, option_strike)
print("\n--- Option Result ---")
my_option.show_details()
my_option.check_profitability()

''' סעיף ד 
הורשה היא כאשר יש לי מחלקה קיימת, אני יכול להרחיב אותה, כלומר המחלקה יורשת מהמחלקה שמעל (האב/האם).
המטרה: ליצור היררכיה של הפשטות.
התוצאה: שימוש חוזר בקוד קיים.
'''