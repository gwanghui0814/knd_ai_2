#os 모듈
"""
import os

print(os.getcwd()) #폴더 경로
path = os.path.join("events", "today.csv") #폴더 경로 생성
print(path)
os.makedirs("events", exist_ok=True) #폴더 생성
print(os.path.exists("events")) #폴더 존재 여부
print(os.path.basename(path)) #파일 이름
print(os.path.splitext("snap_001.jpg")) #파일 이름과 확장자 분리
print(os.path.dirname(path))

"""

import os

# (1) 오늘 쓸 폴더 3개 만들기
for folder in ["events", "snapshots", "reports"]:
    path = os.path.join(folder)
    os.makedirs("snapshots", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    print(folder, "준비:", os.path.exists(folder))

# (2) 날짜별 이벤트 파일 경로
day = "20261203"
path = os.path.join("events","events_" + day + ".csv")
print("경로:", path)
print("이미 있나?", os.path.exists(path))

# (3) 스냅샷 이름에서 확장자 분리 → 이미지만
for name in ["snap_001.jpg", "snap_002.png", "memo.txt"]:
    stem, ext = os.path.splitext(name)
    if ext in (".jpg", ".png"):
        print("  이미지:", stem)

import sample
print(sample.get_grade(80))
print(sample.THRESHOLD)