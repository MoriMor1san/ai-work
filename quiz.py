#"動"=="動詞"，"名"=="名詞","形"=="形容詞","副"=="副詞","前"=="前置詞","接"=="接続詞","感"=="感動詞"

import csv

import os

import datetime

if not os.path.exists("quiz_log.csv"):
      with open("quiz_log.csv","a",encoding="utf-8",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(["date","word","meaning","source","result"])

      
wrong_words= {"reference":"(名)推薦，照会，参照,(動)言及する","inspection":"(名)点検，検査，視察","anticipate":"(動)予想する，予期する","suspend":"(動)一時停止する，つるす","certificate":"(名)証明書，免許状，終了証"}
score = 0


for word in wrong_words:
    print(word)
    input("Enterキーを押して意味を確認する")

    meaning=wrong_words[word]

    print(meaning)
    choice = input("わかりましたか？(y/n)")

    date=str(datetime.date.today())
    source = "単語帳"
    
    if choice == "y":

        result = "hit"

        score += 1
        print("正解です！")
    else:

        result = "miss"
        print("不正解です！")

    #print(date,word,meaning,source,result)

    with open("quiz_log.csv","a",encoding="utf-8",newline="") as f:
          writer=csv.writer(f)
          writer.writerow([date,word,meaning,source,result])


input("あなたの結果は～，Enter")

if score == len(wrong_words):
      print("全問正解です！！！")
       
elif score > 0:
      print(str(score) + "問正解です！")

else:
        print("全問不正解，もう一度頑張ろう！!")
