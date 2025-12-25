import tkinter as tk
import random
import numpy as np

MENU = [("김치찌개", 450), ("비빔밥", 600), ("제육볶음", 700), ("치킨", 900), ("피자", 850), ("된장찌개", 420), ("불고기", 650), ("라면", 500), ("초밥", 550), ("샐러드", 300)]

def recommend():
  try:
    k = max(1, int(entry.get()))
  except:
    k = 3
    entry.delete(0, tk.END)
    entry.insert(0, "3")
  
  random.seed()
  choices = random.sample(MENU, k if k <= len(MENU) else len(MENU))
  names = [c[0] for c in choices]
  cals = np.array([c[1] for c in choices])
  avg = cals.mean()
  lbl.config(text = f"추천 메뉴: {names}\n평균 칼로리: {avg:.0f} kcal")

root = tk.Tk()
root.title("랜덤 메뉴 추천기")

tk.Label(root, text = "추천 개수:").pack(side = "left", padx = 6, pady = 8)

entry = tk.Entry(root, width = 4)
entry.insert(0, "3")
entry.pack(side = "left")

tk.Button(root, text = "추천", command = recommend).pack(side = "left", padx = 6)

lbl = tk.Label(root, text = "버튼을 눌러 추천받으세요", justify = "left")
lbl.pack(padx = 8, pady = 10)

root.mainloop()