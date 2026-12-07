#카메라 시간대 통계
#데이터
events = [("09:05", "CAM01", "정상", 25), ("09:15", "CAM03", "위험", 78),
          ("09:40", "CAM01", "PPE미착용", 60), ("10:20", "CAM01", "위험", 82),
          ("10:45", "CAM02", "정상", 30), ("11:10", "CAM03", "위험", 91)]

#1번 카메라별 : {카메라: 건수}
cam_counts = {}
for time, cam, status, score in events:
    cam_counts[cam] = cam_counts.get(cam, 0) + 1
print(f"카메라별 건수: {cam_counts}")

#2번 시간대별 : {"09시: 건수,..."} 앞 두글자
time_counts = {}
for time, cam, status, score in events:
    hours = time[:2]
    time_counts[hours] = time_counts.get(hours, 0) + 1
print(f"시간대별: {time_counts}건")

#3번 카메라마다 CAM01:{유형:건수} 
cam_numbers = {}
for time, cam, status, score in events:
    if cam not in cam_numbers:
        cam_numbers[cam] = {}

    cam_numbers[cam][status] = cam_numbers[cam].get(status, 0) + 1
print(cam_numbers)

#4번 카메라별 최고 점수:{카메라: 점수}
cam_high_scores = {}
for time, cam, status, score in events:
    if cam not in cam_high_scores:
        cam_high_scores[cam] = score
    else:
        if score > cam_high_scores[cam]:
            cam_high_scores[cam] = score
print(sorted(cam_high_scores.items()))

