# m02u02L04 (Anagram)

str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

# Boşlukları kaldır.
str_1 = str_1.replace(" ", "")
str_2 = str_2.replace(" ", "")

# Tüm harfleri büyük harfe çevir.
str_1 = str_1.upper()
str_2 = str_2.upper()

# Listeye dönüştür.
list_1 = list(str_1)
list_2 = list(str_2)

# Listeleri sırala.
list_1.sort()
list_2.sort()

# Liste öğelerini string olarak birleştir.
str_1 = "".join(list_1)
str_2 = "".join(list_2)

# Her iki stringi karşılaştır.
if str_1 != "" and str_1 == str_2:
    print("Anagram")
else:
    print("Anagram değil...")
