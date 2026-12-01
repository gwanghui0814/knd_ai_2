#alert_messages.py
worker = "김안전"
camera = "CAM03"
score = 78
conf = 0.92

#위험 감지
print(f"[위험] {camera} {worker} {score}점")

#PPE 신뢰도, 백분율
print(f"[PPE] {worker} : {conf:.2f}")
print(f"[PPE] {worker} : {conf*100:.1f}%")