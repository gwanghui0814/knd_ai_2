from safety_utils import THRESHOLD

def get_grade(score):
    if score >= THRESHOLD:
        return "위험"
    return "정상"

print("__name__" , __name__)

if __name__ == "__main__":
    print("sample 자체테스트", get_grade(40))