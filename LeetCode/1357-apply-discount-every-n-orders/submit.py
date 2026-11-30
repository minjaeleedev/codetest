class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.pmap = {p: prices[i] for i, p in enumerate(products)}
        self.cur = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cur += 1
        subtotal = sum([self.pmap[product[i]] * amount[i] for i in range(len(product))])
        return (
            subtotal * (100 - self.discount) / 100
            if self.cur % self.n == 0
            else subtotal
        )


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
