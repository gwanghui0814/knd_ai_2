#작업자 정보 받아 출입 판정 시스템
allowed = ["김안전", "이안전", "박안전", "최안전", "유안전"]
denial = ""

# 1. 작업자 정보 입력
name = input("이름: ").strip()
has_id = input("출입증? y/n: ").strip().lower() == "y"
ppe = input("PPE 착용? y/n: ").strip().lower() == "y"
hour = int(input("시간(0-23): "))
risk = int(input("위험 점수(0-100): "))

#2. 점수 조정
factor  = 1.0
if not ppe:
    factor *= 1.5
if not 6<= hour <=18:
    factor *= 1.2

adjusted_risk = risk * factor

# 3. 출입 조건 판단
if name not in allowed:
    denial = "미등록 인원 출입불가"
elif not has_id:
    denial = "출입증 없음"
elif not ppe:
    denial = "PPE 미착용"
elif not (6 <= hour <= 18):
    denial = "야간 출입불가"

#4. 결과 출력
print("="*30)
print(f"작업자: {name}")
print(f"출입증: {'O' if has_id else 'X'}")
print(f"PPE: {'O' if ppe else 'X'}")
print(f"시간: {hour}시")
print(f"위험 점수: {risk}점")
print(f"조정 점수: {adjusted_risk}점")
print(f"출입 판정: {'X' + denial if denial else 'V 허가'}")
print("="*30)
