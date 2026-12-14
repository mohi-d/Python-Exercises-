
warehouse = {}

while True:
    print("\n1. افزودن کالا")
    print("2. ثبت فروش")
    print("3. گزارش کالاهای روبه اتمام")
    print("4. محاسبه ارزش کل انبار")
    print("5. نمایش کالاها")
    print("6. خروج")

    choice = int(input("انتخاب کنید: "))

    if choice == 1:
        name = input("نام کالا: ")
        price = int(input("قیمت هر کالا: "))
        quantity = int(input("تعداد موجودی: "))

        warehouse[name] = {
            "price": price,
            "quantity": quantity
        }

        print("کالا با موفقیت ثبت شد.")

    elif choice == 2:
        name = input("نام کالای فروخته شده: ")

        if name in warehouse:
            amount = int(input("تعداد فروش: "))

            if amount <= warehouse[name]["quantity"]:
                warehouse[name]["quantity"] -= amount
                print("فروش با موفقیت ثبت شد.")
            else:
                print("موجودی کافی نیست.")
        else:
            print("کالا پیدا نشد.")

    elif choice == 3:
        print("کالاهای روبه اتمام:")

        for name, info in warehouse.items():
            if info["quantity"] <= 5:
                print(name, "موجودی:", info["quantity"])

    elif choice == 4:
        total = 0

        for name, info in warehouse.items():
            total += info["price"] * info["quantity"]

        print("ارزش کل انبار:", total, "ریال")

    elif choice == 5:
        for name, info in warehouse.items():
            print(name,
                  "قیمت:", info["price"],
                  "موجودی:", info["quantity"])

    elif choice == 6:
        print("خروج از برنامه")
        break

    else:
        print("انتخاب نامعتبر است.")