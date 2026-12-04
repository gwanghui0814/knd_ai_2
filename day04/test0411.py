#실습 시간별 점수를 누적하며 합계

#데이터
times =["09:00", "10:00", "11:00", "12:00", "13:00"]
scores = [25, 35, 78, 45, 82]

#결과 값 선정
max_score = scores[0]
max_time = times[0]
total = 0

#반복문
for time, score in zip(times, scores):
    total += score
    if max_score < score:
        max_score = score
        max_time = time
    if score >= 70:
        print(f"경고 {time}시 : {score}점")

#결과 출력
print(f"합계 {total}, 평균 {total/len(times):.1f}")
print(f"최고 {max_score}점 ({max_time})")
# 경고 출력
for time, score in zip(times, scores):
    if score >= 70:
        print(f" {time}시: {score}점")