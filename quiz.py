#"動"=="動詞"，"名"=="名詞","形"=="形容詞","副"=="副詞","前"=="前置詞","接"=="接続詞","感"=="感動詞" "構文","熟語"

import sys

import csv

import os

import datetime

if not os.path.exists("quiz_log.csv"):
    with open("quiz_log.csv","a",encoding="utf-8",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date","word","meaning","source","result"])

      
wrong_words = {}

with open("words.txt","r",encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        word, meaning = line.split("|", 1)
        wrong_words[word] = meaning
            

score = 0
count = 0

if len(wrong_words) == 0:
    print("単語が登録されていません，.txtを確認してください")
    sys.exit()

while True:
     
    try:
        limit = int(input("出題数を入力してください！！（※半角数字）"))
      
    except ValueError:
        print("整数を入力してください！！")
        continue

    if 0 < limit <= len(wrong_words):
        break
      
    print("出題数が範囲外です")
      

for word in wrong_words:
    print(word)
    input("Enterキーを押して意味を確認する")

    meaning = wrong_words[word]

    print(meaning)

    while True:

        choice = input("わかりましたか？(y/n)")

        if choice in ("y", "n"):
            break
      
        print("y or n のどちらかで入力してください！")

    
    date = str(datetime.date.today())
    source = "単語帳"
    
    if choice == "y":

        result = "hit"

        score += 1
        print("正解です！")
    else:

        result = "miss"
        print("不正解です！")

    count += 1


    with open("quiz_log.csv","a",encoding="utf-8",newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date,word,meaning,source,result])

    if count == limit:
        break

input("あなたの結果は～，Enter")

if score == count:
    print("全問正解です！！！")
       
elif score > 0:
    print(f"{score}問正解です！")

else:
    print("全問不正解，もう一度頑張ろう！!")
