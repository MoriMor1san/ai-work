age=input("今の年齢は？")
age=int(age) + 1
print(f"来年は{age}歳です")
if age >= 20:
    print("来年は成人(お酒もOK）ですね！")
elif 18<=age<20:
    print("来年は成人（お酒はまだ）ですね！")
else:
    print("来年はまだ未成年ですね！")
