names = "키보드,마우스,모니터,스피커"
prices = "35000,15000,180000,25000"
quantities = "2,3,1,2"

name_list = names.split(",")
price_list = list(map(int, prices.split(",")))
quantity_list = list(map(int, quantities.split(",")))

amount_list = []
print("===== 상품 주문 내역 =====")

for i, (name, price, quantity) in enumerate(zip(name_list, price_list, quantity_list)) :
    amount = price * quantity
    amount_list.append(amount)

    print(f"{i+1}. {name}")
    print(f"가격 : {price:,}원")
    print(f"수량 : {quantity}개")
    print(f"주문 금액 : {amount:,}원")
    print()

print("===== 주문 결과 =====")
print(f"전체 주문 수량 : {sum(quantity_list)}")
print(f"총 주문 금액 : {sum(amount_list):,}")

max_amount = max(amount_list)
max_index = amount_list.index(max_amount)

print(f"최고 주문 금액 상품 : {name_list[max_index]}")
print(f"최고 주문 금액 : {max_amount:,}")