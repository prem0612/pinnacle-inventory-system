import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="pinnacle"
)

cursor = conn.cursor()

def add_product(name, quantity, price):
    query = "INSERT INTO products (name, quantity, price) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, quantity, price))
    conn.commit()
    print("Product added successfully")

def view_products():
    cursor.execute("SELECT * FROM products")
    for row in cursor.fetchall():
        print(row)

def place_order(product_id, order_qty):
    cursor.execute("SELECT quantity FROM products WHERE id = %s", (product_id,))
    result = cursor.fetchone()

    if result and result[0] >= order_qty:
        cursor.execute("INSERT INTO orders (product_id, quantity) VALUES (%s, %s)", (product_id, order_qty))
        cursor.execute("UPDATE products SET quantity = quantity - %s WHERE id = %s", (order_qty, product_id))
        conn.commit()
        print("Order placed successfully")
    else:
        print("Not enough stock")

def delete_product(product_id):
    cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
    conn.commit()
    print("Product deleted")

while True:
    print("\n1. Add Product\n2. View Products\n3. Place Order\n4. Delete Product\n5. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        qty = int(input("Enter quantity: "))
        price = float(input("Enter price: "))
        add_product(name, qty, price)

    elif choice == 2:
        view_products()

    elif choice == 3:
        pid = int(input("Enter product id: "))
        qty = int(input("Enter quantity: "))
        place_order(pid, qty)

    elif choice == 4:
        pid = int(input("Enter product id: "))
        delete_product(pid)

    elif choice == 5:
        break
