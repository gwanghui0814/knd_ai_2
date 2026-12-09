"""
#random 모듈
import random

#random.seed(42)
print(random.randint(1, 100)) #1~100 사이의 정수 출력
print(random.random()) #0~1 사이의 실수 출력
print(random.choice(["A구역", "B구역", "C구역"])) #리스트에서 랜덤으로 하나 선택
print(random.sample(["CAM01", "CAM02", "CAM03", "CAM04"], 2)) #리스트에서 랜덤으로 2개 선택
print(round(random.uniform(0.5, 1.0), 2)) #0.5~1.0 사이의 실수 출력
"""

#실습
import random
#random.seed(7)

# (1) 작업자 5명의 위험 점수 (0~100)
names = ["김안전", "이작업", "박관리", "정안전", "최현장"]
scores = {}
for name in names:
    scores[name] = random.randint(0,100)
print(scores)

# (2) 오늘 순찰할 구역 2곳 (겹치지 않게)
zones = ["A구역", "B구역", "C구역", "D구역"]
print("순찰:", random.sample(zones, 2))

# (3) 프레임 10장 감지 결과 : 30% 확률로 X
frames = ""
for i in range(10):
    if random.random() <0.3:
        frames += "X"
    else:
        frames += "O"
print("감지:", frames, "/ 위반", frames.count("X"))