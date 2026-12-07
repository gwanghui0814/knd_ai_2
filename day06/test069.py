#PPE 점검 시스템 만들기

#문제: 작업자 4명의 착용 보호구를 필수 보호구와 비교해 점검 결과 집계

#데이터
required ={"helmet", "vest", "shoes"}
workers = {
    "W001": {"name": "김안전", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
    "W002": {"name": "이작업", "team": "B팀", "ppe": {"helmet"}},
    "W003": {"name": "박관리", "team": "A팀", "ppe": {"helmet", "vest"}},
    "W004": {"name": "정안전", "team": "B팀", "ppe": set()},
}

#1번 :작업자 마다 완전 착용 V 이름: 완전착용/ 아니면 이름:[빠진 것] 미착용
for wid, info in workers.items():
    if info["ppe"] == required:
        print(f"{info['name']}: V 완전착용")
    else:
        missing = required - info["ppe"]
        print(f"{info['name']}: {sorted(missing)} 미착용")

#2번: 팀별 미착용
team_counts = {}
for team, info in workers.items():
    if info["ppe"] != required:
        team=info["team"]
        team_counts[team] = team_counts.get(team, 0) + 1
print(f"팀별 미착용: {team_counts}")

#3번 종류별 부족
for ppe in required:
    missing_count = sum(1 for info in workers.values() if ppe not in info["ppe"])
    print(f"{ppe} 부족: {missing_count}명")
    
#4번 위험작업자
for wid, info in workers.items():
    if info["ppe"] != required:
        if len(required - info["ppe"]) <= 2:
            print(f"{info['name']} 위험작업자")
