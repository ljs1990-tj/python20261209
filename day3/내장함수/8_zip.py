names = ["민수", "지우", "유나"]
scores = [80, 90, 100]

for name, score in zip(names, scores) :
    print(name, score)

for i, name in enumerate(names) :
    print(f"{i+1}번째 : {name}")