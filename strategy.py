class PayByCard:

    def pay(self,amount):
        return f"Paid {amount} using Card"
    
class PayByPayPal:

    def pay(self,amount):
        return f"Paid {amount} using PayPal"
    
class PayContext:

    def __init__(self,strategy):
        self.strategy=strategy

    def execute_payment(self,amount):
        return self.strategy.pay(amount)

# Example usage :

pay_strategy=PayByCard()

PayContextObj=PayContext(pay_strategy)

print(PayContextObj.execute_payment(200))  # Output: Paid 100 using Card