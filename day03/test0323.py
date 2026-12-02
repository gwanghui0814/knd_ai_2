hour = int(input("시간: "))
helmet = input("헬멧: y/n: ").strip().lower()
vast = input("조끼: y/n: ").strip().lower()
if helmet == "y":
    helmet_score = 0
else:
    helmet_score = 50
if vast == "y":
    vast_score = 0
else:
    vast_score = 50
risk = helmet_score + vast_score

safety_score = 100 - risk
if not (8 <= hour <= 18):
    print("작업 불가: 야간 작업 불가")
elif safety_score < 100:
    print(f"작업 불가: {safety_score}점")
else:
    print(f"작업 준비 완료: {safety_score}점")