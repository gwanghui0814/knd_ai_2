#실습 6가지 현장상황마다 알맞은 자료구조를 골라 만들고 결과 출력

#시간 순으로 쌓이는 이벤트 3건
events = [
    ("09:00", "CAM01", "정상"),
    ("09:15", "CAM02", "위험")
]
events.append(("09:30", "CAM01", "위험"))

#ID로 찾는 작업자
workers = {
    "W001": "김안전",
    "W002": "이작업"
}
#바뀌면 안 되는 카메라 좌표
cams = {
    "CAM01": (120, 80),
    "CAM02": (300,150)
}
#켜진 카메라 목록
on_cams = set()

#카메라별 "위험"건수
counts ={}
for time, cam, status in events:
    if status == "위험":
        counts[cam] = counts.get(cam, 0) + 1
#오전(김안전, 이작업) 오후(이작업, 박관리) 모두 일한 사람
morning = {"김안전", "이작업"}
afternoon = {"이작업", "박관리"}
all_workers = morning & afternoon

#출력
print(f"이벤트: {len(events)}건, 마지막: {events[-1][0]}")
print(f"W002 작업자: {workers['W002']}")
print(f"CAM02 위치: x={cams["CAM02"][0]}, y={cams["CAM02"][1]}")
print(f"CAM03 켜짐: {'CAM03' in on_cams}")
print(f"카메라별 위험: {counts}")
print(f"종일 근무: {sorted(all_workers)}")


