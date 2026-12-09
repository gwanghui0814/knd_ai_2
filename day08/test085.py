"""
text ="abc"
try:
    score = int(text)
    print("점수 : ", score)
except ValueError:
    print("숫자가 아닙니다.")

try:
    avg = 100/0
except ZeroDivisionError:
    avg = 0

else:
    print("나눗셈 성공")
finally:
    print("평균:", avg)
"""

#실습
# (1) 문자열 → 정수, 실패하면 None
def to_int(text):
    try:
        return int(text)
    except ValueError:
        return None

print(to_int("85"), to_int("8 5"), to_int(""))

# (2) 평균 : 빈 리스트면 0
def safe_average(scores):
    try:
        return sum(scores) / len(scores)
    except ZeroDivisionError:
        return 0

print(safe_average([70, 80]), safe_average([]))

# (3) 작업자 조회 : 없는 ID면 "미등록"
workers = {"W001": "김안전", "W002": "이작업"}
def find_worker(wid):
    try:
        return workers[wid]
    except KeyError:
        return "미등록"

print(find_worker("W001"), find_worker("W009"))

# (4) 여러 값 변환 : 성공·실패 개수
raw = ["85", "abc", "42", "", "91"]
ok, fail = 0, 0
for r in raw:
    try:
        int(r)
        ok += 1
    except ValueError:
        fail += 1
print(f"성공 {ok}건, 실패 {fail}건")