"""
#함수 구조
def greet(name):
    print(f"{name}님 안전 점검을 시작합니다!")

greet("홍길동")
greet("이안전")

def add(a, b):
    if type(a) == int and type(b) == int:
        result = a + b
        return result
    else:
        return "숫자만 입력해주세요"

print(add("안녕", "하세요"))
print(add(10, 20))
"""
#실습

def show_header():
    print("=" * 16 + " 안전관제 시스템 v1.0 " + "=" * 16)

show_header()

# (2) 매개변수 1개 : 작업자 인사
def greet_worker(name):
    print(f"{name}님, 오늘도 안전한 하루 되세요")

greet_worker("김안전")
greet_worker("이작업")

# (3) 숫자를 받는 함수
def show_score(score):
    print(f"현재 위험 점수: {score}점")

show_score(45)
show_score(82)

# (4) 매개변수 3개 : 이벤트 로그
def log_event(time, camera, event):
    print(f"[{time}] {camera} : {event}")

log_event("09:15", "CAM03", "PPE미착용")
log_event("10:20", "CAM01", "위험구역침범")
