"""
#리스트 슬라이싱

scores = [78, 85, 92, 65, 70, 88]

print(scores[0:3]) #[78, 85, 92]
print(scores[:3]) #[78, 85, 92]
print(scores[-3:]) #[65, 70, 88]
print(scores[::2]) #[78, 92, 70]
print(scores[::-1]) #[88, 70, 65, 92, 85, 78]
"""

# 슬라이드 7. 실습 - 슬라이싱으로 마지막 5건 추출 (학생용)
#
# [조건]
#   ① 이벤트 6건 중 처음 3건을 first_3에
#   ② 마지막 5건을 recent_5에 (뒤에서부터 세는 번호 사용)
#   ③ 최근 것부터 거꾸로 정렬된 목록을 reversed_e에
#   ④ 최근 5건은 한 줄에 하나씩, 가장 최근 이벤트는 따로 출력
#
#   확인: 슬라이싱 뒤에도 원본 개수는 6건 그대로

events = ["09:05 CAM01 정상", "09:18 CAM03 위험",
          "09:25 CAM02 정상", "09:30 CAM01 PPE미착용",
          "09:45 CAM04 정상", "10:00 CAM02 위험구역"]
#① 이벤트 6건 중 처음 3건을 first_3에
first_3 = events[:3]
#② 마지막 5건을 recent_5에 (뒤에서부터 세는 번호 사용)
recent_5 = events[-5:]
#③ 최근 것부터 거꾸로 정렬된 목록을 reversed_e에
reversed_e = events[::-1]
#④ 최근 5건은 한 줄에 하나씩
for e in events[-5:]:
    print(f" - {e}")

#, 가장 최근 이벤트는 따로 출력 / 건수
print(f"최신 이벤트:{events[-1]}")
print(f"원본{len(events)}건")

#events.reverse() 리스트가 뒤집힘
#numbers.sort() 리스트가 정렬됨
