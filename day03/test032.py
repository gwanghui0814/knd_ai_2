score = 68

if score >= 70:
    print("위험 점수입니다.")
    print("관제실에 알림 전송")

print("이 줄은 항상 실행")

#if 코드 연습

has_helmet = True
has_vast = False

if has_helmet: 
    print("헬멧 착용")
if has_vast:
    print("조끼 착용")

score = int(input("점수: "))
if score >= 70:
    print(f"위험 점수: {score}")

#실습
score = 85
if score >= 70:
    print("위험 점수")
if score >= 50:
    print("주의 점수")
if score == 85:
    print("85점")