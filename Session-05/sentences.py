
sentence = input("یک جمله وارد کنید: ")

words = sentence.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

print("تعداد تکرار کلمات:")

for word, number in count.items():
    print(word, ":", number)
