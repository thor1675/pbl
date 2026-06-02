import random
from datetime import datetime

greetings = ["やあ", "こんにちは", "Hi", "Hello", "おお"]
quotes = [
    "コードは未来へ送る手紙",
    "git push は儀式である",
    "全てのバグは知識への招待",
    "今日の一行が、明日の自分を救う",
]

print(f"{random.choice(greetings)}, thor!")
print(f"今は {datetime.now().strftime('%Y-%m-%d %H:%M')}.")
print(f"  -> {random.choice(quotes)}")
print("push 成功で世界に1コミット追加")
print("\033[1;35m" + "💜 thor's first push 💜" + "\033[0m")
print("\033[1;32m" + "  > status: OK" + "\033[0m")

