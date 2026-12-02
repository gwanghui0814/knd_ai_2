"""
print(bool(0), bool(""), bool(None))
print(bool(75), bool("안전"))

name = ""
if name:
    print("이름 있음")
else:
    print("이름 없음")

events = None
if events is not None:
    print("아직 이벤트가 없음")
else:
    print("이벤트 있음")

#빈 값 검사 패턴
name = input("이름: ").strip()
if not name:
    print("이름을 입력하세요")
else:
    print(f"입력된 이름: {name}")

#in연산자
allowed = ["이혁수", "문구", "이광희"]
name = input("이름: ").strip()

if name in allowed:
    print(f"{name}님 진입 허용")

forbidden_zones = ["고압설비실", "고압가스실"]
zone = "B동 1층"
if zone not in forbidden_zones:
    print("진입 허용")
"""

#실습
# 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다

allowed = ["김안전", "이작업", "박관리"]
restricted = ["A동 옥상", "고압설비실"]

name = input("이름: ").strip()
zone = input("구역: ").strip()

# (1)(2) 명단과 구역 검사
if name not in allowed:
    print("✗ 미등록 작업자")
elif zone in restricted:
    print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
else:
    print(f"✓ {name}님 {zone} 진입 허용")

# (3) 위반 키워드 탐지
memo = input("현장 메모: ")
if "낙하" in memo or "누출" in memo:
    print("🚨 긴급 키워드 감지")