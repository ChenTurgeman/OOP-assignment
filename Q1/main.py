''' סעיף א '''
class Invoice:
    def __init__(self, invoice_number, customer_name, item_description, amount, date):
        self.__invoice_number = invoice_number
        self._customer_name = customer_name
        self.item_description = item_description
        self.amount = amount
        self.date = date

    @property
    def invoice_number(self):
        return self.__invoice_number
    
    @property
    def customer_name(self):
        return self._customer_name
    
    def calculate_vat(self):
        vat = self.amount * 0.18
        return vat
    
    def invoice_printing(self):
        print("\n--- Invoice Details ---")
        print(f"The invoice number is: {self.invoice_number}")
        print(f"The customer's name is: {self.customer_name}")
        print(f"Item Description: {self.item_description}")
        print(f"The amount (before VAT) is: {self.amount}")
        print(f"The date is: {self.date}")

'''סעיף ב '''
print("___ create new invoice ___")

invoice_num = input("Enter invoice number: ")
invoice_name = input("Enter customer name: ")
invoice_description = input("Enter item description: ")
invoice_amount = float(input("Enter amount: "))
invoice_date = input("Enter date: ")

my_invoice = Invoice(invoice_num, invoice_name, invoice_description, invoice_amount, invoice_date)        
my_invoice.invoice_printing()

vat_amount = round(my_invoice.calculate_vat(), 2)
total_amount = round(my_invoice.amount + vat_amount, 2)

print(f"VAT amount is: {vat_amount: }")
print(f"Total to pay: {total_amount: }")


''' סעיף ג 
אנקפסולציה (כימוס) היא אריזה ביחד של כל הנתונים ואת הפונקציות שמטפלות בהם.
המטרה: להסתיר את הנתונים מפני פגיעות אגביות, כלומר, לעשות private לנתונים ורק אם
רוצים לשנות משהו אז קוראים לפונקציה שבודקת מה מציעים לשנות והאם הגיוני
תוצאה של כימוס היא הגנה על הנתונים
''' 