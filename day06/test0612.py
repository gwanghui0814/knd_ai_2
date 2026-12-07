#출입 체류 관리

#데이터
access_log = [("08:50", "김안전", "입장", "정문"), ("09:10", "김안전", "이동", "고압설비실"),
              ("09:00", "이작업", "입장", "정문"), ("09:30", "이작업", "이동", "A구역"),
              ("09:40", "박관리", "입장", "정문"), ("10:00", "박관리", "이동", "고압설비실"),
              ("10:20", "박관리", "퇴장", "정문")]
danger_zones = {"고압설비실"}

inside = set()
paths = {}
visitors= {}

#1번 현재 안에 있는 사람 / 2번 이동경로 / 3번 구역별 방문자
for time, name, action, zone in access_log:
    if action == "입장":
        inside.add(name)
    elif action == "퇴장":
        inside.remove(name)
    if action == "이동":
        if name not in paths:
            paths[name] = []
        paths[name].append(zone)
    if zone not in visitors:
        visitors[zone] = set()
    visitors[zone].add(name)


print(f"현재 안에 있는 사람: {inside}")
print(f"이동경로: {paths}")
print(f"구역별 방문자: {visitors}")