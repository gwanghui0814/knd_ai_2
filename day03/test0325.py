#실습 안전모 착용 판정기
name = input("작업자 이름: ").strip()
helmet = input("안전모 착용 여부 y/n: ").strip().lower() == "y"
hour = int(input("시간(0-23): "))
zone = input("작업 구역: ").strip()
danger_zone =["고소작업장", "고열 공장"]
if not name:
    print("이름 없음")
elif not helmet:
     print(f"{name} 작업 불가: 안전모 미착용")
elif zone in danger_zone:
    print(f"{name} 작업 불가: {danger_zone} 위험 구역")
else:
    print(f"{name} 작업 허가")
    