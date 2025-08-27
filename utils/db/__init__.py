from tabulate import tabulate
import sqlite3

url = r'C:\JaloliddinMadina\dars35\tg_bot\bot.db'
conn = sqlite3.connect(url)
curr = conn.cursor()


# qidiruv
def search_category():
    while True:
        category = input("Qaysi Kategoriya?: ")
        if not category:
            break
        with conn:
            sql_query = f"""SELECT
            c.name, p.name, p.description, p.price, p.discount_precent, p.unit, p.weight, p.dimensions, p.size,  p.stock,
            p.manufactured_date, p.expiry_date FROM Category c INNER JOIN Products p ON c.id == p.category_id WHERE c.name like '{category}%';"""
            datas = curr.execute(sql_query).fetchall()

        headers = ['Category', 'Product', 'Description', 'Price', 'Discount %', 'Unit', 'Weight',
                   'Dimensions', 'Size', 'Stock', 'Manufactured Date', 'Expiry Data']
        print(tabulate(datas, headers, 'grid'))
    return "Qidiruvchan chiqildi!"


# ma'lumotlar qo'shish uchun
def insert():
    name = input("Product name NOT NULL: ")
    if not name:
        raise ValueError("name bo'sh bo'lishi mumkin emas")

    description = input("Product desc: ")
    price = int(input("Product price: "))
    discount_precent = input("Product discount precent: ")
    stock = int(input("Product stock: "))
    unit = input('Product unit ("kg", "l", "g", "ml", "piece", "box") NOT NULL: ')
    if not unit:
        raise ValueError("uni bo'sh bo'lishi mumkin emas")

    weight = int(input('Product weight: '))
    dimensions = input('Product dimentions: ')
    size = input(
        "Product size ('XS', 'S', 'M', 'L', 'XL', 'XXL', 'XXXL', '40', '42', '44', '46', '48', '50', '52', 'P', 'T') OR IS NULL: ")
    manufactured_date = input('Product manufactured_date: ')
    expiry_date = input('Product expiry_date: ')

    while True:
        category_name = input(f"{name} qaysi kategoriyaga mansub?: ")
        category_id = curr.execute(f"SELECT id FROM Category WHERE name like '{category_name}%'").fetchall()
        if len(category_id) > 1:
            print(f"Iltimos {name} categoriyasini aniqroq yozing!")
        else:
            print(category_id)
            category_id = category_id[0][0]
            print(category_id)
            break

    sql_query = (f"""INSERT INTO Products (category_id, name, description, price, discount_precent, stock, unit, weight, 
    dimensions, size, manufactured_date, expiry_date) VALUES ({category_id}, "{name}", "{description}", {price}, 
    {discount_precent}, {stock}, "{unit}", {weight}, "{dimensions}", "{size}", "{manufactured_date}", "{expiry_date}")""")

    with conn:
        curr.execute(sql_query)
    return "Ma'lumot saqlandi!"


# Uyga Vazifa:
def update(field, value, pk):
    sql = f"""UPDATE Products SET {field}={value!r} WHERE id={pk};"""
    with conn:
        curr.execute(sql)
    return "Maxsulot muvafaqqiyatli yangilandi!"


def product_exists(product):
    """
    Product bor yoki yo'qlini aniqlab beradi.
    """
    sql = f"""SELECT id, name, description, price, stock, size, dimensions, manufactured_date, expiry_date 
    FROM Products WHERE name like '{product}%';"""
    datas = curr.execute(sql).fetchall()
    headers = ['id', 'name', 'description', 'price', 'stock', 'size', 'dimensions', 'manufactured_date', 'expiry_date']
    return tabulate(datas, headers, tablefmt='grid')



# mahsulotni o'chirish
def delete(pk):
    sql = f"""DELETE FROM Products WHERE id={pk};"""
    with conn:
        curr.execute(sql)
    return "Ma'lumot muvafaqqiyatli o'chirildi!"


def search_products():
    pass


while True:
    option = input("Qidiruv (Kat.., Pro..): (sk, sp), Qo'shish: (i), Yangilash: (u), Delete: (d) : ").lower()
    if not option:
        print("Operatsiya to'xtatildi!")
        break
    elif option == 'u':
        product = input('Yagilanadigan biror bir mahsulotni nomini kiriting: ')
        table_datas = product_exists(product)
        print(table_datas)
        pk = int(input("Yangilamoqchi bo'lgan mahsulotingiz idisini kiriting: "))
        field = input("Yangilash ustini tanglang: [name, description, price, discount_precent, \n"
                      "stock, unit, weight, dimensions, size, manufactured_date, expiry_date]: ")
        value = input(f"{field} qiymatini kiriting: ")

        x = update(field, value, pk)
        print(x)

    elif option == 'd':
        product = input('O`chirladigan biror bir mahsulotni nomi: ')
        table_datas = product_exists(product)
        print(table_datas)

        delete_id = input("O'chiriladigan mahsulotni id'sini kiriting: ")
        res = delete(delete_id)

        print(res)

    elif option == 'sk':
        x = search_category()
        print(x)
        continue
    elif option == 'sp':
        x = search_products()
        print(x)
        continue
    elif option == 'i':
        x = insert()
        print(x)
        continue
    else:
        print("Nogtog'ri operatsiya tanladingiz!")
