
movies = []

while True:
    print("\n1. افزودن فیلم")
    print("2. حذف فیلم")
    print("3. نمایش فیلم ها")
    print("4. مرتب سازی الفبایی")
    print("5. خروج")

    choice = int(input("انتخاب کنید: "))

    if choice == 1:
        name = input("نام فیلم: ")
        genre = input("ژانر فیلم: ")

        movie = (name, genre)
        movies.append(movie)

        print("فیلم اضافه شد.")

    elif choice == 2:
        name = input("نام فیلم برای حذف: ")

        found = False

        for movie in movies:
            if movie[0] == name:
                movies.remove(movie)
                found = True
                print("فیلم حذف شد.")
                break

        if not found:
            print("فیلم پیدا نشد.")

    elif choice == 3:
        for movie in movies:
            print("نام:", movie[0], "| ژانر:", movie[1])

    elif choice == 4:
        movies.sort()
        print("لیست به ترتیب الفبایی مرتب شد.")

    elif choice == 5:
        print("خروج از برنامه")
        break

    else:
        print("انتخاب نامعتبر است.")
