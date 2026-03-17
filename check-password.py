# parol -> 8 belgidan kop bolishi garak
# parol -> raqam qatnashishi garak
# parol -> kaminda 1 dona katta harf
# parol -> kaminda 1 dona raqam

passwords = {}

def check_password(password):
    num, harf = [], []
    count = 0
    flag = False

    for let in password:
        if let.isdigit():
            num.append(let)
        else:
            if let.isupper():
                harf.append(let)
                flag = True
            else:
                harf.append(let)
    uzunlik = len(num) + len(harf)
    if flag:
        if len(num) >= 1 and uzunlik >= 8 or ("_" in harf or "." in harf):
            count += 1
            passwords.update({f"Password-{count}" : password})
            return "Parolingiz o'rnatildi!"
    return "Bu zaif parol, boshqa parol tanlang!"

pas = input("Parolingizni kiriting: ")
print(check_password(pas))
print(passwords)
