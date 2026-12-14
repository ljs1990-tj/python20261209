def analyze_workout(name, *minutes) :
    count = len(minutes) # 운동 일수
    total = sum(minutes) # 운동 시간
    avg = total / count # 평균
    max_time = max(minutes) # 최대 시간
    success_count = 0

    for minute in minutes :
        if minute >= 30 :
            success_count += 1

    success_rate = success_count / count * 100
    grade = ""
    if success_rate >= 80 :
        grade = "우수"
    elif success_rate >= 50 :
        grade = "보통"
    else :
        grade = "노력 필요"

    print(f"회원 이름 {name}")
    print(f"전체 운동 일수 : {count}일")
    print(f"총 운동 시간 : {total}분")
    print(f"평균 운동 시간 : {avg:.1f}일")
    print(f"최대 운동 시간 : {max_time}분")
    print(f"목표 달성 일수 : {success_count}일")
    print(f"목표 달성률 : {success_rate}%")
    print(f"평가 : {grade}")
    print()


    # 회원 이름: 민수
    # 전체 운동 일수: 3일
    # 총 운동 시간: 135분
    # 평균 운동 시간: 45.0분
    # 최대 운동 시간: 60분
    # 목표 달성 일수: 3일
    # 목표 달성률: 100.0%
    # 평가: 우수







analyze_workout("민수", 30, 45, 60)
analyze_workout("지영", 20, 15, 40, 25)
analyze_workout("수빈", 60, 90)
analyze_workout("현우", 10, 30, 50, 20, 40)