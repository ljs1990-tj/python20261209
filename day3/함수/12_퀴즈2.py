books = {
    "파이썬": 3,
    "자바": 2,
    "데이터베이스": 1,
    "HTML": 0
}

# 회원 이름, 도서명, 대출 신청 수량
requests = [
    ("민수", "파이썬", 2),
    ("지영", "자바", 1),
    ("수빈", "파이썬", 2),
    ("현우", "HTML", 1),
    ("지민", "데이터베이스", 1),
    ("유진", "리액트", 1),
    ("서준", "자바", 1)
]

def check_available(books, title, quantity) :
    if title not in books :
        return False, "존재하지 않는 도서"

    if books[title] == 0 : 
        return False, "남은 도서 없음"

    if quantity > books[title] :
        return False, "수량 부족"

    return True, "대출 성공"

def borrow_book(books, title, quantity=1) :
    books[title] -= quantity


success_count = 0
fail_count = 0
total_count = 0
print("===== 도서 대출 처리 결과 =====")
for name, title, quantity in requests : 
    available, message = check_available(books, title, quantity)
    if available :
        borrow_book(books, title, quantity)
        success_count += 1
        total_count += quantity
        print(f"{name} / {title} {quantity}권 : {message}")
        # 민수 / 파이썬 2권: 대출 성공
    else :
        fail_count += 1
        print(f"{name} / {title} {quantity}권 : 대출 실패 ({message})")

print()
print("===== 대출 결과 집계 =====")
print(f"전체 대출 신청 : {len(requests)}")
print(f"대출 성공 : {success_count}")
print(f"대출 실패 : {fail_count}")
print(f"총 대출 도서 : {total_count}")
# 전체 대출 신청: 7건
# 대출 성공: 4건
# 대출 실패: 3건
# 총 대출 도서: 5권

print("===== 남은 도서 현황 =====")
for title, quantity in books.items() :
    if quantity == 0 :
        print(f"{title} : {quantity}권 (대출 불가)")
    else :
        print(f"{title} : {quantity}권")