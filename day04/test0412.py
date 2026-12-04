#데이터
detections = "OOOXOOXXXOOOOXXOOOOO"

#결과값 선정
total = 0
streak = 0

#프레임 설정
for frame, d in enumerate(detections, start=1):

 

#X인 프레임마다 알림 
    if d == "X":
        total += 1
        streak += 1
        print(f"프레임 {frame:02d}: 안전모 미착용")
    if d == "O":
        streak = 0
    if streak == 3:
        print(f"프레임{frame:02d}: 3프레임 연속 미착용 - 알림")

#결과 출력
rate = total / len(detections) * 100
print(f"전체 {len(detections)}프레임 중 위반 {total}회 ({rate:.0f}%)")  