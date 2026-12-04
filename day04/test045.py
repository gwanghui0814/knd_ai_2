"""
cameras = ["CAM01", "CAM02", "CAM03"]
workers = ["김안전","이안전"]

for cam in cameras:
    for worker in workers:
        print(f"[{cam}] → {worker}")

for x in range(1,10):
    for y in range(1,10):
            print(f"({x} x {y} = {x * y})")
"""

cameras = ["CAM01", "CAM02", "CAM03"]
workers = ["김안전", "이작업", "박관리", "정안전"]

# (1) 카메라 × 작업자 매트릭스
total = 0
for cam in cameras:
    print(f"[{cam}]")
    for w in workers:
        print(f" → {w}")
        total += 1
print(f"총 {total}건 ({len(cameras)} × {len(workers)})")

# (2) 시간대 × 카메라 점검표
for hour in range(9, 12):
    line = f"{hour:02d}시 |"
    for cam in cameras:
        line += f" {cam} ✓"
    print(line)