#실습 이벤트 로그에서 카메라별 발생횟수를 집계하고 최다 카메라를 찾는다.

events = ["CAM01", "CAM02", "CAM01", "CAM03", "CAM02", "CAM01"]
c1, c2, c3 = 0, 0, 0

for e in events:
    if e == "CAM01":
        c1 += 1
    elif e == "CAM02":
        c2 += 1
    elif e == "CAM03":
        c3 += 1

if c1 >= c2 and c1 >= c3:
    top_camera = "CAM01"
elif c2 >= c1 and c2 >= c3:
    top_camera = "CAM02"
else:
    top_camera = "CAM03"

print(f"최다 발생: {top_camera}")
total = c1 + c2 + c3
print(f"합계 {total}건 / 이벤트 {len(events)}건")