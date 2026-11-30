class Cashier:
    # Hash Table: O(p) space, where p is the size of products

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        # O(p) time

        self.total_customers = 0
        self.n = n
        self.discount = discount
        self.prices = {}
        for product, price in zip(products, prices):
            self.prices[product] = price

    def getBill(self, product: list[int], amount: list[int]) -> float:
        # O(m) time, where m is the size of product

        self.total_customers += 1
        total_cost = 0
        for p, a in zip(product, amount):
            total_cost += self.prices[p] * a
        if self.total_customers % self.n == 0:
            total_cost *= (100 - self.discount) / 100
        return total_cost


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
