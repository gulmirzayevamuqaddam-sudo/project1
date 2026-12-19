
# BANKOMAT TIZIMI

balans = 1000000

while True:
    print("\n===== BANKOMAT =====")
    print("1. Balansni ko'rish")
    print("2. Pul qo'yish")
    print("3. Pul yechish")
    print("4. Chiqish")

    tanlov = input("Menyudan tanlang: ")

    if tanlov == "1":
        print("Sizning balansingiz:", balans, "so'm")

    elif tanlov == "2":
        summa = int(input("Qancha pul qo'ymoqchisiz? "))

        if summa > 0:
            balans += summa
            print("Pul muvaffaqiyatli qo'yildi!")
            print("Yangi balans:", balans, "so'm")
        else:
            print("Noto'g'ri summa!")

    elif tanlov == "3":
        summa = int(input("Qancha pul yechmoqchisiz? "))

        if summa <= 0:
            print("Noto'g'ri summa!")

        elif summa > balans:
            print("Xatolik! Balansingizda buncha pul yo'q.")

        else:
            balans -= summa
            print("Pul muvaffaqiyatli yechildi!")
            print("Qolgan balans:", balans, "so'm")

    elif tanlov == "4":
        print("Bankomat xizmatidan foydalanganingiz uchun rahmat!")
        break

    else:
        print("Noto'g'ri tanlov! Qaytadan urinib ko'ring.")
