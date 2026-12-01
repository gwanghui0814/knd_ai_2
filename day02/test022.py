# 보호구 착용 여부
helmet = True
vest = True
shoes = False

# 안전점수
score = 85

# 현재 시각
time = 14

# 모든 보호구 착용 여부
all_ppe = helmet and vest and shoes

# 하나라도 미착용했는지 확인
any_off = not helmet or not vest or not shoes

# 안전점수 충족 여부
score_ok = score >= 70

# 작업 가능 시간 확인
time_ok = 9 <= time < 18

# 종합 판단
work_ok = all_ppe and score_ok and time_ok

print(f"보호구 전체 착용: {all_ppe}")
print(f"보호구 미착용 존재: {any_off}")
print(f"안전점수 충족: {score_ok}")
print(f"작업 가능 시간: {time_ok}")
print(f"작업 가능 여부: {work_ok}")