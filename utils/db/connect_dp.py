import sqlite3

from aiohttp.web_routedef import delete

url = "C:/JaloliddinMadina/dars35/tg_bot/bot.db"
conn = sqlite3.connect(url)
curr = conn.cursor()

#sql_query = 'SELECT * FROM User'
#datas = curr.execute(sql_query). fetchall()
#for data in datas:
    #print(data)

#who = input("Kim??:  ")
#sql_query = f"SELECT id, first_name FROM User WHERE first_name='{who}';"
#data = curr.execute(sql_query).fetchall()
#for dt in data:
    #print(f"id: {dt[0]}, Fullname: {dt[1] + ' ' + dt[2]}")


# 1 uy ishi
#char = input("Qaysi harf bilan boshlanuvchi ismlar kerak?\nBelgi:")

#sql_query = f"SELECT * FROM User WHERE first_name like '{char}%';"
#datas = curr.execute(sql_query).fetchall()

#for data in datas:
 #print(data)
 #if not datas:
     #print("Foydalunvchilar topilmadi!")




# 2-uy ishi
#first_name = input("First name?: ")
#last_name = input("Last name?: ")
#phone = input("Phone?: ")
#birthday = input("Birthday (dd.mm.yyyy)?: ")
#address = input("Address?: ")
#email = input("Email?: ")
#passport = input("Passport?: ")

# sql_query = """INSERT INTO User (first_name, last_name, phone, birthday, address, email, passport)
# VALUES ('%s', '%s', '%s', '%s', '%s', '%s', '%s');
# """ % (first_name, last_name, phone, birthday, address, email, passport)

# sql_query = f"""INSERT INTO User (first_name, last_name, phone, birthday, address, email, passport)
# VALUES ('{first_name}', '{last_name}', '{phone}', '{birthday}', '{address}', '{email}', '{passport}');
# """

#sql_query = """INSERT INTO User (first_name, last_name, phone, birthday, address, email, passport)
#VALUES ('{}', '{}', '{}', '{}', '{}', '{}', '{}');
 #""".format(first_name, last_name, phone, birthday, address, email, passport)

#curr.execute(sql_query)
#conn.commit()
#curr.close()
#print('Ma`lumot saqlandi!')

#sql_query = """SELECT COUNT(*) FROM User;"""
#followers = curr.execute(sql_query).fetchone()
#followers = followers[0] if followers else 0
#print(f"User jadvalda {followers} ta obunachi bor.")



# 3 uy ishi
#import sqlite3

#conn = sqlite3.connect("database.db")
#curr = conn.cursor()

#new_name = input("Yangi ismingizni kiriting: ")

#sql_query = "UPDATE User SET first_name = ? WHERE id = 1;"
#curr.execute(sql_query, (new_name,))

#conn.commit()
#conn.close()

#print("Foydalanuvchi ismi yangilandi.")




# 4 uy ishi
#import sqlite3

#conn = sqlite3.connect("database.db")
#curr = conn.cursor()

#choice = input(" Nimani o'chirmoqchisiz? (User/Books): ").strip().lower()
#if choice == "user":
    #user_id = input("O'chiriladigan foydalanuvchi ID sini kiriting: ")
    #sql_query = "DELETE FROM User WHERE id = ?;"
    #curr.execute(sql_query, (user_id,))
    #print("Foydalanuvchi o'chirildi.")
#elif choice == "books":
    #book_id = input("O'chiriladigan kitob ID sini kiriting: ")
    #sql_query = "DELETE FROM Books WHERE id = ?;"
    #curr.execute(sql_query, (book_id,))
    #print("Kitob o'chirildi.")
#else:
    #print("Noto'g'ri tanlov qilindi.")

#conn.commit()
#conn.close()


#def delete_user(id):
    #user = who_is_by_id(id)
    #if user:
        #print(user)
        #confirm = input("Yangilshni tasdiqlaysizmi? (y/n):")
        #match confirm.lower():
            #case 'y':
                #sql_query = """DELETE FROM User WHERE id=?"""
                #with conn:
                    #curr.execute(sql_query,(id,))
                #print(f"{id} li user muvofaqiyatli yangilandi!")
            #case 'n':
                #print("Buyruq bekor qilindi!")
            #case _:
                #print("Bunday operator mavjud emas!")
    #else:
        #print(f"{id}-id lik shaxs topilmadi!")





    #delete_user = [1]
    #for user in delete_user:
        #delete_user(user)





#numbers = [10, 20, 30]
#numbers[1] = 25
#print(numbers, "Bu aperator o'chirildi")
