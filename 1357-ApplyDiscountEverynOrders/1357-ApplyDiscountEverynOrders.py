# Last updated: 11/30/2026, 6:07:09 PM
1class Cashier:
2
3    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
4        self.n = n
5        self.discount = discount 
6        self.products = products
7        self.prices = prices
8        self.customers = 1
9        
10
11    def getBill(self, product: list[int], amount: list[int]) -> float:
12        bill = 0
13        for i in range(len(product)):
14            bill += self.prices[self.products.index(product[i])] * amount[i]
15        
16        if self.customers % self.n == 0:
17            bill *= 1 - (self.discount/100)
18        self.customers += 1
19        return bill
20
21        
22
23
24# Your Cashier object will be instantiated and called as such:
25# obj = Cashier(n, discount, products, prices)
26# param_1 = obj.getBill(product,amount)