# 위험값 설정
danger = 70
warn = 50
safe = 30

# 단일 점수 비교
print(danger == 60)
print(warn > 60)
print(safe < 60)
score = 65
is_danger = score >= danger
is_warn = score >= warn
is_safe = score <= safe

print(f"위험인가? {is_danger}")
print(f"안전한가? {is_safe}")

# 작업자 3명 비교
worker_1_score = 90
worker_2_score = 75
worker_3_score = 120

print(worker_1_score >= worker_2_score)
print(worker_2_score <= worker_3_score)
print(worker_3_score != worker_1_score)

# 연쇄 비교
print(0 <= worker_1_score <= 100)
print(0 <= worker_2_score <= 100)
print(0 <= worker_3_score <= 100)