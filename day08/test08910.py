# ■ 문제  09:00부터 이벤트 10건을 무작위로 만들어 CSV로 저장하고 다시 읽어 확인하라.
# ■ 데이터  seed 2026, ZONES 3개, TYPES 4개, FIELDS 4칸, start = 2026-12-03 09:00
# ■ 만들 함수
#    ① make_event(t) → {발생시각, 위치, 유형, 점수} 한 건
#       점수는 정상이면 0~40, 아니면 50~100
#    ② generate(n, start) → 직전 시각에서 3~20분씩 더해 가며 n건
# ■ 저장  events/sim_20261203.csv (날짜는 start에서 만든다)
# ■ 출력 예
#    10건 저장 → events/sim_20261203.csv
#      2026-12-03 09:06 C구역 위험구역침범 82
#    마지막 이벤트: 2026-12-03 11:03
#
# [힌트] 막히면 하나씩 보세요
#   • 유형을 먼저 뽑고, 그 유형으로 점수 범위를 정한다
#   • 시각 → t.strftime("%Y-%m-%d %H:%M")
#   • t = t + timedelta(minutes=random.randint(3, 20))
#   • 경로 → os.path.join("events", "sim_" + start.strftime("%Y%m%d") + ".csv")
#   • 확인은 list(csv.DictReader(f)) 후 rows[:3], rows[-1]

import csv, os, random
from datetime import datetime, timedelta
random.seed(2026)
ZONES = ["A구역", "B구역", "C구역"]
TYPES = ["헬멧미착용", "조끼미착용", "위험구역침범", "정상"]
FIELDS = ["발생시각", "위치", "유형", "점수"]
start = datetime(2026, 12, 3, 9, 0)

# 여기에 코드를 작성하세요
random.seed(2026)
def make_event(t):
    zone = random.choice(ZONES)
    type = random.choice(TYPES)
    if type == "정상":
        score = random.randint(0, 40)
    else:
        score = random.randint(50, 100)
    return {
        "발생시각": t.strftime("%Y-%m-%d %H:%M"),
        "위치": zone,
        "유형": type,
        "점수": score
    }
def event_time(t):
    return t + timedelta(minutes=random.randint(3, 20))

def generate(n, start):
    events = []
    t = start

    for i in range(n):
        t = event_time(t)
        events.append(make_event(t))

    return events

os.makedirs("events", exist_ok=True)
path = os.path.join("events","sim_"+ start.strftime("%Y%m%d") + ".csv")
events = generate(10, start)

with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(events)
print(f"{len(events)}건 저장 -> {path}")
with open(path, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

for r in rows[:3]:
    print(r["발생시각"], r["위치"], r["유형"], r["점수"])

print("마지막 이벤트:", rows[-1]["발생시각"])
