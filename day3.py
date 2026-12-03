total=0
for i in range(1,11):
    total = total + i
    print(total)
print(f"合計は{total}です。")
while True:
    word = input("合言葉は？")
    if word == "python":
        print("ok")
        break
    else:
        print("違います。")
        