"""
import os
os.makedirs("notes", exist_ok=True)

with open("notes/check.txt", "w", encoding="utf-8") as f:
    f.write("09:00 A구역 통로 확보\n") #write() 파일에 글을 쓰는 방법
    f.write("09:30 B구역 누유 발견\n") #주의사항 1: 줄바꿈\n 을 써야 줄바꿈이 된다. / 2.문자열만 가능
   #f.write(3333) #숫자는 쓸 수 없다.

with open("notes/check.txt", "a", encoding="utf-8") as f:
    f.write("10:00 C구역 이상 없음\n")

with open("notes/check.txt", "r", encoding="utf-8") as f: #read() 모든 문자열이 한 줄로 출력
   # print(f.read())
    lines=f.readlines() #readlines() 모든 문자열을 리스트로 출력
print(lines)
for line in lines:
    print(line.strip())
"""
#실습
import os
from re import M
os.makedirs("notes", exist_ok=True)
PATH = "notes/check.txt"

# (1) 새 파일로 시작 (제목 한 줄)
with open(PATH, "w", encoding="utf-8") as f:
    f.write("작업 전 점검 메모\n")

# (2) 메모 3줄 이어 쓰기
memos = ["보호구 착용 확인", "비상구 통로 확보", "B구역 누유 발견"]
with open(PATH, "a", encoding="utf-8") as f:
    for m in memos:
        f.write(m+"\n")

# (3) 다시 읽어 번호 붙여 출력 (첫 줄은 제목)
with open(PATH, "r", encoding="utf-8") as f:
    lines = f.readlines()
print(lines[0].strip())
num = 1
for line in lines[1:]:
    print(f"  {num}. {line.strip()}")
    num += 1

# (4) "누유"가 들어간 줄만 찾기
for line in lines:
    if "누유" in line:
        print("확인 필요:", line.strip())