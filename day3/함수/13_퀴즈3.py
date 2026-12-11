def calculate_order(name, *prices):
    count = len(prices)
    total = sum(prices)

    if total >= 50000:
        discount_rate = 0.1
    elif total >= 30000:
        discount_rate = 0.05
    else:
        discount_rate = 0

    discount = total * discount_rate
    final_price = total - discount

    print(f"손님 이름: {name}")
    print(f"주문 개수: {count}개")
    print(f"총 주문 금액: {total:,}원")
    print(f"할인 금액: {discount:,.0f}원")
    print(f"최종 결제 금액: {final_price:,.0f}원")
    print()



print("===== 주문 내역 =====")

calculate_order("민수", 8000, 12000)
calculate_order("지영", 15000, 9000, 18000)
calculate_order("수빈", 7000)
calculate_order("현우", 12000, 15000, 8000, 20000)