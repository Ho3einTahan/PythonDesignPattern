class Factory:

    def createProduct(self,product_type):
        if product_type=="A":
            return ProductA()
        elif product_type=="B":
            return ProductB()
        elif product_type=="C":
            return ProductC()
        else:
            raise ValueError("Unknown product type")

class ProductA:
    def buy(self):
        return "Product A purchased"

class ProductB:
    def buy(self):
        return "Product B purchased"

class ProductC:
    def buy(self):
        return "Product C purchased"
    
# Example usage :

factory=Factory()

product=factory.createProduct("A")

print(product.buy())  # Output: Product A purchased
