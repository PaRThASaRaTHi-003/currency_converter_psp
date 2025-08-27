#Currency Converter Project

class CurrencyConverter:
    #Class attribute
    exchange_rates = {
        "USD" : 1.0,
        "BDT" : 121.64,
        "EUR" : 0.88,
        "GBP" : 0.74,
        "INR" : 86.01,
        "IQD" : 0.31
    }
    #Initialization
    def __init__(self, amount, from_currency, to_currency):
        self.amount = amount
        self.from_currency = from_currency
        self.to_currency = to_currency
    #Instance Method
    def convert(self):
        if self.from_currency not in CurrencyConverter.exchange_rates or \
        self.to_currency not in CurrencyConverter.exchange_rates:
            return "Invalid currency not in our System"
        
        base_amount = self.amount / CurrencyConverter.exchange_rates[self.from_currency]
        converted_amount = base_amount * CurrencyConverter.exchange_rates[self.to_currency]
        return round(converted_amount, 2)
    
    @classmethod #to access class variable
    def update_rate(cls, currency, new_rate):
        cls.exchange_rates[currency] = new_rate
    
    @staticmethod #to call it without creating an instance
    def is_valid_currency(user_given_currency):
        return user_given_currency.upper() in CurrencyConverter.exchange_rates

class Logger:
    def log(self, user, converter):
        result = converter.convert() #Association

        print(f"record: {user} converted {converter.amount} {converter.from_currency} --> {result} {converter.to_currency}")


if __name__ == "__main__": #to check if a Python file is executed as the main script
    #Updates Rates First
    CurrencyConverter.update_rate("BDT", 130)
    
    amount = float(input("Enter amount: "))
    from_currency = input("Enter your Currency: ")
    to_currency = input("Enter your desired Currency in which you want to Convert: ")
    user = input("Enter your Name: ")

    converter = CurrencyConverter(amount, from_currency, to_currency) #object created

    if not CurrencyConverter.is_valid_currency(from_currency) or \
    not CurrencyConverter.is_valid_currency(to_currency):
        print("Invalid Currency: we don't have that currency in our system")
    else:
        Log_obj= Logger() #creating an object of logger class
        Log_obj.log(user, converter)

