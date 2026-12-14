
students = {}

while True:
    print("\n1. افزودن دانشجو")
    print("2. نمایش نمرات و معدل")
    print("3. خروج")

    choice = int(input("انتخاب کنید: "))

    if choice == 1:
        name = input("نام دانشجو: ")

        grades = {}
        n = int(input("تعداد دروس: "))

        for i in range(n):
            lesson = input("نام درس: ")
            grade = float(input("نمره: "))

            grades[lesson] = grade

        students[name] = grades

        print("اطلاعات دانشجو ثبت شد.")

    elif choice == 2:

        for name, grades in students.items():

            total = 0

            for lesson, grade in grades.items():
                print(lesson, ":", grade)
                total += grade

            average = total / len(grades)

            print("نام دانشجو:", name)
            print("معدل:", round(average, 2))

    elif choice == 3:
        break

    else:
        print("انتخاب نامعتبر است.")
