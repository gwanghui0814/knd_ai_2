#작업자 정보 입력 받아 출입 허가
name = input("이름: ").strip()
has_id = input("출입증? y/n: ").strip().lower() =="y"
hour = int(input("시간: "))

allowed = ["최안전", "김안전", "이안전"]
denial = ""
if name not in allowed: dential = "미등록"
elif not has_id: dential = "출입증 없음"
elif not (6<= hour <= 22): dential = "야간"
print("X" + denial if denial else "V 허가")