"""
#다중 반환값
def min_max(scores):
    min_s = min(scores)
    max_s = max(scores)
    return min_s, max_s

low, high = min_max([78, 65, 92, 45, 70])
print(low, high)
result = min_max([50,60])
print(result)
"""

#실습
# (1) 세 값 반환
def calc_stats(scores):
    avg = sum(scores) / len(scores)
    return avg, max(scores), min(scores)

avg, high, low = calc_stats([92, 45, 80, 63])
print(f"평균 {avg:.1f}, 최고 {high}, 최저 {low}")

# (2) 결과와 오류를 함께 : 성공 (값, None) / 실패 (None, 메시지)
def check_score(score):
    if 0 <= score <= 100:
        return score, None
    return None, "범위 밖 점수"

for s in [85, 150]:
    value, err = check_score(s)
    if err is not None:
        print(f"{s}: 오류 - {err}")
    else:
        print(f"{s}: 정상 값 {value}")