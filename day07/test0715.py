# ■ 문제  카메라별 프레임 감지 기록과 이벤트로 일일 요약을 만드는 함수 4개를 작성하라.
# ■ 만들 함수
#    ① count_violations(detections) → X 프레임 수
#    ② find_alert_frames(detections, n=3) → X가 n번 연속된 순간의 프레임 번호 리스트
#    ③ count_by(events, key) → {key 값: 건수}
#    ④ summarize(name, detections, events) → 요약 3줄을 리스트로 반환 (①~③ 사용)
# ■ 출력 예 (일부)
#    [CAM03] 위반 7/20프레임 (35%)
#      연속 알림 프레임: [3, 13]
#    CAM03 2연속 기준: [2, 12]
# ■ 제출  safety_note/day07/note_functions.py 저장 → commit·push
#
# [힌트] 막히면 하나씩 보세요
#   • ①은 4일차 프레임 카운터를 그대로 함수 안으로
#   • ②는 4일차 연속 알림: X면 streak += 1, 아니면 0
#   • streak == n인 순간에만 기록 → 한 구간에서 한 번만
#   • 프레임 번호는 1부터 → frame = i + 1
#   • ③은 6일차 카운터 패턴, 키 이름을 매개변수로 받는다

# 저장 위치: safety_note/day07/note_functions.py
# 카메라: (프레임별 감지 O=착용 X=미착용, 이벤트 목록)
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}

# 여기에 코드를 작성하세요
def count_violations(detections):
    count = 0
    for x in detections:
        if x =="X":
            count += 1
    return count
#detections.count("X")

def find_alert_frames(detections, n=3):
   frames = []
   streak = 0
   for i in range(len(detections)):
    frame = i + 1
    if detections[i] == "X":
        streak += 1
        if streak == n:
            frames.append(frame)
        else: streak = 0
    return frames
def count_by(events, key):
    counts = {}

    for e in events:
        counts[e[key]] = counts.get(e[key], 0) + 1
    return counts

def summarize(name, detections, events):
    v = count_violations(detections)
    rate = v/ len(detections) *100
    text1 = [f"[{name}] 위반 {v}/{len(detections)} 프레임 ({rate:.0f})"
        ,f"연속 알림 프레임: {find_alert_frames(detections)}"]
    return text1


for cam in cams:
    det, e = cams[cam]
    for line in summarize(cam, det, e):
        print(line)