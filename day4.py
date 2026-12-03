items = []
for i in range(3):
    item = input("買うものは？")
    items.append(item)
for item in items:
    print(item)
print(f"ぜんぶで{len(items)}個です")