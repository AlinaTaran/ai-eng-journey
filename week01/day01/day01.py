# # --- Змінні і рядки ---
# name = "Alina"
# count = 3
# print(f"Hi, {name}! You have {count} tasks")
#
# # --- Списки (як масиви в JS) ---
# tasks = ["setup", "syntax", "quiz"]
# tasks.append("commit")  # як push
# print(tasks)
# print(tasks[0])  # перший
# print(tasks[-1])  # останній
# print(tasks[1:3])  # як slice(1, 3)
# print(len(tasks))  # як .length
#
# # --- Словники (як об'єкти в JS) ---
# usage = {"input": 1200, "output": 300}
# usage["cached"] = 800
# print(usage)
# print(usage["input"])
# print(usage.get("missing", 0))  # якщо ключа нема — 0
#
# # --- map/filter в один рядок ---
# prices = [0.5, 1.2, 3.0, 0.1]
# expensive = [p * 2 for p in prices if p > 1]
# print(expensive)

# ===== ПРАКТИКУМ =====

# 1. Залиш слова, довші за 3 символи, великими літерами → ['AGENTS', 'PYTHON']
words = ["ai", "rag", "agents", "python", "llm"]
# твій код
print([word.upper() for word in words if len(word) > 3])

# 2. Порахуй, скільки разів трапляється кожне слово → {'the': 3, 'cat': 1, ...}
sentence = "the cat and the dog and the bird"
# твій код
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
print(counts)

# 3. Поміняй значення a і b місцями одним рядком → a=2, b=1
a = 1
b = 2
# твій код
a, b = b, a
print(a, b)

# 4. Знайди унікальні теги з обох списків (set) → {'rag', 'llm', 'agents', 'python'}
tags1 = ["rag", "llm", "python"]
tags2 = ["llm", "agents", "rag"]
# твій код
print(set(tags1) | set(tags2))

# 5. Розверни список через зріз → [5, 4, 3, 2, 1]
nums = [1, 2, 3, 4, 5]
# твій код
print(nums[::-1])

# 6. Зроби словник {слово: довжина} → {'ai': 2, 'rag': 3, ...}
# (використай words із задачі 1)
# твій код
print({word: len(word) for word in words})

# 7. Знайди найстаршого користувача → {'name': 'Bob', 'age': 41}
users = [
    {"name": "Ann", "age": 28},
    {"name": "Bob", "age": 41},
    {"name": "Kate", "age": 35},
]
print(max(users, key=lambda user: user["age"]))

# 8. Склей список у рядок через кому → 'setup, syntax, quiz, commit'
# (використай tasks)
# твій код
tasks = ["setup", "syntax", "quiz"]
print(", ".join(tasks))


# 9. Розпакуй координати у дві змінні lat і lon і виведи їх
point = (50.45, 30.52)
# твій код
lat, lon = point
print(lat, lon)

# 10. Виведи таблицю з вирівнюванням через f"{name:<10}{score:>5}"
scores = {"Ann": 92, "Bob": 7, "Kate": 100}
# твій код
for name, score in scores.items():
    print(f"{name:<10}{score:>5}")
