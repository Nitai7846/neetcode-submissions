class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:

        if not self.stack:
            self.stack.append((price,1))
            return self.stack[-1][1]
        
        last_val = self.stack[-1][0]
        if last_val > price:
            self.stack.append((price,1))
            return self.stack[-1][1]
        
        total_days = 1
        while self.stack and self.stack[-1][0] <= price:
            last_val, days = self.stack.pop()
            total_days += days 
        
        self.stack.append((price, total_days))
        return self.stack[-1][1]





        



        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)