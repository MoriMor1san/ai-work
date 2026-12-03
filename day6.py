profile={"age": 21 , "gender" : "male" , "location" : "okinawa" , "name" : "Daichi" }
print(profile["age"])
profile["next_age"] = 22
print(profile)

key = input("知りたい項目は？")
if key in profile:
    print(f"{key}は{profile[key]}です")
else:
    print("その項目はありません")
