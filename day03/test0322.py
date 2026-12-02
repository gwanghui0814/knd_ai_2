"""
event_type = "PPE 미착용"

match event_type:
    case "위험 감지" :
        print("위험")
    case "PPE 미착용" :
        print("PPE 미착용")
    case "정상":
        print("정상")
    case _:
        print("알 수 없는 이벤트")

"""
#실습
danger_type = input("위험 종류:").strip()

match danger_type:
    case "낙하" | "누출" | "화재" | "감전" | "폭발":
        print("작업 중지 및 대피")
    case "PPE 미착용" | "작업자 작업 미숙지":
        print("작업 미허가 및 재교육")
    case "출입증 미숙지"  | "작업자 미등록":
        print("작업 불가")
    case _:
        print("정상 작업 실시")

