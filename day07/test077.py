#* 와 **
"""
import turtle


def greet_workers(*names):
    print(type(names),names)
    for n in names:
        print(f"{n}님 안전 점검 시작")

greet_workers("김안전", "박관리")
greet_workers("김안전", "박관리", "이작업")

def configure(**options):
    print(type(options),options)
    for key, value in options.items():
        print(f"{key}: {value}")
configure(threshold=80, sound=True, name ="김안전")
"""

# (1) 작업자 n명 인사
def greet_workers(*names):
    print(f"총 {len(names)}명 점검 시작")
    for name in names:
        print(f"  {name}님, 안전한 하루 되세요")

greet_workers("김안전", "이작업")
greet_workers("박관리", "정안전", "최현장")

# (2) 팀 이름 + 점수 n개
def calc_team_score(team, *scores):
    avg = sum(scores) / len(scores)
    print(f"{team}: 평균 {avg:.1f}, 최고 {max(scores)}, 최저 {min(scores)}")

calc_team_score("A팀", 78, 65, 92)
calc_team_score("B팀", 85, 70)

# (3) 알림 설정 : 기본 설정에 받은 옵션만 덮어쓴다
def configure_alert(**options):
    settings = {"threshold": 70, "sound": True, "repeat": 1}
    for key, value in options.items():
        settings[key] = value
    print(settings)

configure_alert()
configure_alert(threshold=80, repeat=3)