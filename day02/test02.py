#안전점수 계산 프로그램
from re import T


ppe_score = 30
training_score = 25
bonus_score = 10
action_score = 20
knowledge_score = 15

print("="*30)
print("step1: 안전점수 계산")
print(f"ppe 점수: {ppe_score}점")
print(f"training 점수: {training_score}점")
print(f"bonus 점수: {bonus_score}점")
print(f"action 점수: {action_score}점")
print(f"knowledge 점수: {knowledge_score}점")
print("="*30)

total = ppe_score + training_score + bonus_score + action_score + knowledge_score
average = total/5
max_score = 100
percent = (total/max_score)*100

print(f"안전점수합계: {total}점")
print(f"안전점수평균: {average:.2f}")
print(f"안전점수백분율: {percent:.1f}%")

#가중치
ppe_weighted_score = 1.5
training_weighted_score = 1.2

weighted_ppe = ppe_score * ppe_weighted_score
weighted_training = training_score * training_weighted_score

#감점
bad_score = 1.5
bad_weighted_score = bad_score * 10

#최종 안전점수
total_score = weighted_ppe + weighted_training + bonus_score + action_score + knowledge_score - bad_weighted_score
print(f"최종 안전점수: {total:.2f}점")
print(f"최종 안전점수 평균: {average:.2f}")
print(f"최종 안전점수 백분율: {(percent)*100:.1f}%")
print(f"감점 이후 안전점수: {total_score-bad_weighted_score}점")

