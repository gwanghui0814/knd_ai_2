#scv구조
"""
import csv, os
os.makedirs("events", exist_ok=True)

rows =[
    ["시각", "구역", "유형", "심각도"],
    ["14:23", "A구역", "헬멧미착용", "상"],
    ["14:25", "B구역", "위험구역침범", "중"]
]
with open("events/today.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f) #writer() 쓰기모드
    writer.writerows(rows) #writerows() 여러줄을 한 번에

with open("events/today.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f) #한줄씩 쉼표로 잘라주는 리스트
    header = next(reader) #next() 첫 줄을 읽기
    for row in reader:
        print(row[1], row[2])
"""
#실습
import csv, os
os.makedirs("events", exist_ok=True)
PATH = "events/zone_check.csv"

# (1) 헤더 + 3행 저장
rows = [["구역", "점검자", "점수"],
        ["A구역", "김안전", "78"],
        ["B구역", "이작업", "92"],
        ["C구역", "박관리", "65"]]
with open(PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# (2) 한 행 이어 쓰기 (a 모드 + writerow)
with open(PATH, "a", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["D구역", "정안전", "85"])
    
# (3) 읽어서 70점 이상만 (점수는 문자열로 읽힌다)
with open(PATH, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        if int(row[-1]) >= 70:
            print(f"{row[0]} {row[1]} {row[2]}점")
