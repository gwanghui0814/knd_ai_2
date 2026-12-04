"""
for n in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    if n> 6 :
        break
    print(n)


for k in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    if k % 2 == 0:
        continue   
    print(k)

"""
events =["정상 09:00", "10:30 정상", "감전  11:15"]

#실습
for danger_type in events:
    print(f"검사: {danger_type}")
    if "감전" in danger_type:
        print("즉시 중단 - 관제실 호출")
        break

scores =[30, 50, 40, 10, 85, 90]
for score in scores:
    if score >= 80:
        print(f"첫 위험 점수{score} 발견")
        break
    print(f"점수: {score}점 정상")


