# 데이터
required = {"helmet", "vest", "shoes"}

workers = {
    "W001": {"name": "김안전", "team": "A팀",
             "ppe": {"helmet", "vest", "shoes"}},
    "W002": {"name": "이작업", "team": "B팀",
             "ppe": {"helmet"}},
    "W003": {"name": "박관리", "team": "A팀",
             "ppe": {"helmet", "vest"}},
    "W004": {"name": "정안전", "team": "B팀",
             "ppe": set()}
}

# 1번: 작업자별 보호구 착용 여부
for wid, info in workers.items():
    if info["ppe"] == required:
        print(f"✓ {info['name']}: 완전 착용")
    else:
        missing = required - info["ppe"]
        print(f"✗ {info['name']}: {sorted(missing)} 미착용")

# 2번: 팀별 미착용
team_counts = {}

for wid, info in workers.items():
    if info["ppe"] != required:
        team = info["team"]
        team_counts[team] = team_counts.get(team, 0) + 1

print(f"팀별 미착용: {team_counts}")

# 3번: 종류별 부족
for ppe in required:
    missing_count = sum(1 for info in workers.values()
                        if ppe not in info["ppe"])
    print(f"{ppe} 부족: {missing_count}명")

# 4번: 위험 작업자
danger = []

for wid, info in workers.items():
    missing = required - info["ppe"]
    if len(missing) >= 2:
        danger.append(info["name"])

print(f"위험 작업자: {danger}")