age = int(input("Yoshni kirit: "))

if age < 0:
    print("yosh 0 dan katta bolishi kerak")
elif age < 7:
    print("Siz bogcha yoshidasiz")
elif age <= 18:
    print("Siz maktab yoshidasiz")
elif age <= 55:
    print("Siz Ishlash yoshidasiz")
elif age < 150:
    print("Siz pensiya yoshidasiz")
else:
    print("yosh 150 dan kichik bolishi kerak")
