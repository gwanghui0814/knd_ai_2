#점수에 따라 5단계 메시지
score = int(input("위험 점수: "))

#조건
if score >= 90: 
    grade = "즉각 조치 필요"
elif score >= 70: 
    grade = "위험 조치 필요"
elif score >= 50: 
    grade = "주의 조치 필요"
elif score >= 30: 
    grade = "경고 조치 필요"
else:
    grade = "안전한 상태"

print(f"위험 점수: {score}점, {grade}")