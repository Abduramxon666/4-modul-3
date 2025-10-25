 1.   talaba = {
    "ism": "Aziza",
    "yosh": 20,
    "kurs": 3,
    "yo'nalish": "Dasturiy injiniring",
    "baho": 4.5
}

print("Boshlang‘ich dictionary:")
print(talaba)
 2.
kalit = input("Qaysi kalitni ko‘rmoqchisiz? ")

qiymat = talaba(kalit, "Bunday kalit mavjud emas!")
print(f"{kalit} -> {qiymat}")
 3.
ochirish_kalit = input("Qaysi kalitni o‘chirmoqchisiz? ")

o‘chirilgan = talaba.pop(ochirish_kalit, "Bunday kalit yo‘q!")
print(f"O‘chirilgan qiymat: {o‘chirilgan}")
print("Yangi dictionary:", talaba)
 4.
print("Kalitlar:", talaba.keys())
print("Qiymatlar:", talaba.values())
 5. 
print("Dictionary elementlari:")
for kalit, qiymat in talaba.items():
    print("{kalit} -> {qiymat}")

