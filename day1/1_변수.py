age = 20
name = "홍길동"
print(age + 5)
# print(name + 10)

user_name = "김철수"
user_age = 30
print(user_name, user_age)

print(type(user_name))
print(type(20).__name__)

print(type(True))
print(type(None))


print("I'm a student")

message = """
안녕하세요
파이썬
재밌다?
ㅋㅋㅋ
"""
print(message)

print("*" * 20)
print(len(message))
print(message[4])

name = "홍길동"
age = 20
print(f"제 이름은 {name}이고 나이는 {age}살입니다.")
print(f"내년에는 {age + 1}살입니다.")

print("가격: " + str(5000))

# input()은 숫자를 입력해도 문자열을 반환합니다.
age_text = input("나이를 입력하세요: ")
age = int(age_text)
print(f"내년 나이: {age + 1}")