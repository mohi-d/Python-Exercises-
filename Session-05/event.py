
event1 = {101, 102, 103, 104, 105}
event2 = {103, 104, 105, 106, 107}

print("شرکت کنندگان رویداد اول:")
print(event1)

print("شرکت کنندگان رویداد دوم:")
print(event2)

common = event1 & event2
print("افراد مشترک:")
print(common)

all_students = event1 | event2
print("تمام شرکت کنندگان:")
print(all_students)