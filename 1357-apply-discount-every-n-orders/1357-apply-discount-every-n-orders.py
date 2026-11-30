class Cashier:

    def __init__(
        self, n: int, discount: int, products: list[int], prices: list[int]
    ):
        self.n = n
        self.factor = (100 - discount) / 100
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = sum(self.prices[p] * q for p, q in zip(product, amount))
        if self.count % self.n == 0:
            return total * self.factor
        return float(total)