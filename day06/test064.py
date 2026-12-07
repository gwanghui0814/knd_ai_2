"""
#딕셔너리 반복문
scores ={"김안전": 78, "이작업": 92, "박관리": 88}

for name in scores.keys():
    print(name)

for s in scores.values():
    print(s)

for name, score in scores.items():
    print(f"{name}: {score}점")
"""

#실습
workers = {
    "W001": {"name": "김안전", "score": 78},
    "W002": {"name": "이작업", "score": 92},
    "W003": {"name": "박관리", "score": 85},
}

# (1) 바깥은 items()로, 안쪽은 키로
for wid, info in workers.items():
    print(f"{wid} {info['name']}: {info['score']}점")

# (2) 80점 이상만
for wid, info in workers.items():
    if info["score"] >= 80:
        print(f"  우수: {info['name']}")

# (3) 평균 : 점수만 모은 리스트
scores = [info["score"] for info in workers.values()]
print(f"평균 {sum(scores) / len(scores):.1f}점")