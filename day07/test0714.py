# ■ 문제  문자열 점수를 함수 체인으로 검사·보정·판정하고 등급별로 세어라.
# ■ 만들 함수 (앞 함수의 결과가 다음 함수의 입력)
#    ① parse_score(text) → 공백 제거 후 (정수, None), 빈 값이면 (None, "빈 값")
#    ② normalize(score) → 0 미만은 0, 100 초과는 100
#    ③ to_grade(score) → 70↑ 위험 / 50↑ 주의 / 정상
#    ④ process(text) → (점수, 등급, 오류)  ①~③을 차례로 부른다
#    ⑤ process_all(texts) → 한 건씩 출력하고 {등급: 개수} 반환
# ■ 출력 예 (일부)
#      '' → 오류: 빈 값
#      '120' → 100점 위험
#    등급별: {'위험': 2, '정상': 2, '주의': 1}
#

raw = ["85", " 42 ", "", "120", "-5", "63"]

# 여기에 코드를 작성하세요
def parse_score(text):
    text = text.strip()
    if text == "":
         return None, "빈 값"
    return int(text), None

def normalize(score):
    if score < 0:
        return 0
    if score > 100:
        return 100
    return score

def to_grade(score):
    if score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    else:
        return "정상"

def process(text):
    score, error = parse_score(text)
        
    if error is not None:
        return None, None, error
    
    score = normalize(score)
    grade = to_grade(score)
    return score, grade, None

def process_all(texts):
    counts = {}

    for text in texts:
        score, grade, error = process(text)

        if error is not None:
            print(f"'{text}' → {score}점 {grade}")
        else:
            print(f"{score}점 {grade}")
            counts[grade] = counts.get(grade, 0) + 1

    return counts

print(f"등급별: {process_all(raw)}")
