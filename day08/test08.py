"""
import math

print(math.sqrt(16))
print(math.pi)
print(math.ceil(2.1)) #올림
print(math.floor(2.9)) #내림
print(round(2.5)) #반올림 #.5일 때 가장 가까운 짝수

worker = (300, 400)
machine = (0,0)
dx = worker[0] - machine[0]
dy = worker[1] - machine[1]
print(math.sqrt(dx**2 + dy**2))

"""
import math

# (1) 두 점 사이 거리
def distance(x1, y1, x2, y2):
    return math.sqrt((x1-x2)**2 + (y1-y2)**2)

# (2) 설비 중심에서 반경 radius 안이면 위험 : (위험 여부, 거리) 반환
def in_danger(worker, center, radius=150):
    d = distance(worker[0], worker[1], center[0], center[1])
    return d <= radius, d

center = (400, 300)
workers = {"김안전": (420, 350), "이작업": (700, 300), "박관리": (300, 200)}
for name, pos in workers.items():
    danger, d = in_danger(pos, center)
    status = "위험" if danger else "안전"
    print(f"{name}: 거리 {d:.1f} → {status}")

# (3) 통로 230m를 카메라 한 대가 40m씩 맡으면 몇 대?
print(f"필요 카메라: {math.ceil(230/40)}대")