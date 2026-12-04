"""
while True:
    answer = input("계속? (q로 종료): ").strip().lower()
    if answer == "q":
        print("종료")
        break #취소
    print(f"입력: {answer}")
"""
#실습
total=0
while True:
    answer = input("계속? (q or quir or 종료 입력): ").strip().lower()
    if answer == "q" or answer == "quit" or answer == "종료":
        print("종료")
        break
    elif not answer:
         continue
    score = int(answer)
    total += score
    print(f"입력 {score}점, 누적 {total}점")

print(f"최종 누적 {total}점")
    