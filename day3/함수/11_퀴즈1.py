visitors = [
    ("민수", 25),
    ("지영", 12),
    ("수빈", 7),
    ("현우", 67),
    ("지민", 17)
]

def get_price(age) :
    if age < 8 :
        return 0
    elif age < 19 :
        return 10000
    elif age < 65 : 
        return 20000
    else :
        return 5000

total_price = 0
free_count = 0

print("===== 놀이공원 입장료 안내 =====")
print()

for name, age in visitors :
    price = get_price(age)

    if price == 0 :
        print(f"{name} ({age}세) : 무료")
        free_count += 1
    else :
        print(f"{name} ({age}세) : {price:,}원")
    total_price += price

print()
print("===== 입장료 정산 =====")
print(f"전체 방문객 : {len(visitors)}명")
print(f"무료 입장객 : {free_count}명")
print(f"총 입장료 : {total_price:,}원")

# 전체 방문객: 5명
# 무료 입장객: 1명
# 총 입장료: 45,000원