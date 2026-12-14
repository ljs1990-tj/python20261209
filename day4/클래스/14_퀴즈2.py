class Beverage : 
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.sold_count = 0

    def sell(self, quantity=1) :
        if quantity > self.stock :
            print(f"{self.name} : 재고 부족")
            return
        self.stock -= quantity
        self.sold_count += quantity
        sales = self.price * quantity
        print(f"{self.name} {quantity}잔 판매 : {sales:,}")
        # 아메리카노 3잔 판매: 9,000원
    def get_sales(self) :
        return self.price * self.sold_count      
      
    def show_info(self) :
        print(f"음료 이름 : {self.name}")
        print(f"가격 : {self.price:,}원")
        print(f"남은 재고 : {self.stock}잔")
        print(f"누적 판매 수량 : {self.sold_count}잔")
        print(f"누적 판매 금액 : {self.get_sales():,}원")
   


coffee = Beverage("아메리카노", 3000, 10)
latte = Beverage("카페라떼", 4500, 5)
tea = Beverage("아이스티", 3500, 8)

# 음료 객체를 리스트에 저장
beverages = [coffee, latte, tea]

print("===== 음료 판매 내역 =====")

coffee.sell(3)
latte.sell(2)
tea.sell(4)
latte.sell(5)
coffee.sell(2)
tea.sell()

total_count = 0
total_sales = 0
for beverage in beverages : 
    beverage.show_info()
    total_count += beverage.sold_count
    total_sales += beverage.get_sales()

print(f"전체 판매 수량: {total_count}잔")    
print(f"전체 매출: {total_sales}원") 


