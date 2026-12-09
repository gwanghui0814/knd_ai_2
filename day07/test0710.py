#docstring 작성법
def get_grade(score):
    """
    ==============================================
    점수를 받아 위험 등급 문자열을 돌려준다.

    args:
        score:0~100위험 점수
    returns:
        위험 / 주의 /정상
    ==============================================
    """


    if score >= 70:
        return "위험"
    elif score >= 50:
        return "주의"
    return "정상"

print(get_grade(30))
help(get_grade)


#실습
# (1) 한 줄 docstring
print("============================================")
def is_dangerous(score):
    """70점 이상이면 True"""
    return score >= 70

# (2) 여러 줄 docstring : Args / Returns
def calc_team_stats(scores):
    """팀 점수의 평균과 최고 점수를 계산한다.

    Args:
        scores: 점수 리스트
    returns:
        (평균, 최고 점수) 튜플
    """
    return sum(scores) / len(scores), max(scores)

# (3) 확인
help(is_dangerous)
print(help(calc_team_stats))
print(calc_team_stats.__doc__)
print("============================================")