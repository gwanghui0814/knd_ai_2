 # 시간대별 누적 시간 초기화
dawn, morning, regular, evening = 0, 0, 0, 0

for hours in range(24):
    if 0 <= hours <= 5:
        score = 50
        state = "심야"
        dawn += 1

    elif 6 <= hours <= 8:
        score = 60
        state = "아침 점검"
        morning += 1

    elif 9 <= hours <= 17:
        score = 70
        state = "정규 작업"
        regular += 1

    else:
        score = 60
        state = "야간"
        evening += 1

    print(f"{hours:02d}:00 {state} (경보 기준 {score}점)")

# 반복문이 끝난 뒤 누적 시간 출력
print(f"심야 {dawn}h, 아침 {morning}h, 정규 {regular}h, 야간 {evening}h")