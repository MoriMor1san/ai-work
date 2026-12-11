#"動"=="動詞"，"名"=="名詞","形"=="形容詞","副"=="副詞","前"=="前置詞","接"=="接続詞","感"=="感動詞"

import csv

wrong_words= {"reference":"(名)推薦，照会，参照,(動)言及する","inspection":"(名)点検，検査，視察","anticipate":"(動)予想する，予期する","suspend":"(動)一時停止する，つるす","certificate":"(名)証明書，免許状，終了証"}
score = 0
for word in wrong_words:
    print(word)
    input("Enterキーを押して意味を確認する")
    print(wrong_words[word])
    choice = input("わかりましたか？(y/n)")

    date = "2026-12-11"
    source = "単語帳"
    
    if choice == "y":

        result = "hit"

        score += 1
        print("正解です！")
    else:

        result = "miss"
        print("不正解です！")

    print(date,word,wrong_words[word],source,result)

    with open("quiz_log.csv","a",encoding="utf-8",newline="") as f:
          writer=csv.writer(f)
          writer.writerow([date,word,wrong_words[word],source,result])


if score > 0:
        print(str(score) + "問正解です！")
else:
        print("全問不正解，もう一度頑張ろう！!")
