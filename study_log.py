from datetime import date

d = input("오늘 날짜: ").strip()

if d == "":
    d = str(date.today())

learned = input("오늘 배운 것: ").strip()
confused = input("헷갈린 점: ").strip()
tomorrow = input("내일 할 것: ").strip()

content = f"""[Study Log]
날짜 : {d}

오늘 배운 것:
- {learned}

헷갈린 점:
- {confused}

내일 할 것:
- {tomorrow}
"""

filename = f"{d}_study.txt"

with open(filename, 'w', encoding="utf-8") as f:
    f.write(content)

print(f"\n저장 완료! 파일명: {filename}")
