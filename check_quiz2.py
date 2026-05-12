import re

file_path = r"d:\KULIAH\SEMESTER 6\APLIKASI MULMED\gigi\index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(r'id="quiz-overlay"', content)
if match:
    print("Found quiz-overlay HTML!")
else:
    print("quiz-overlay NOT FOUND!")

match2 = re.search(r'function renderQuiz\(\)', content)
if match2:
    print("Found renderQuiz!")
else:
    print("renderQuiz NOT FOUND!")

