import psycopg2
from psycopg2 import sql
from datetime import date

DB_CONFIG = {
    'host': 'localhost',
    'port': 5436,
    'database': 'ford_workshop',
    'user': 'forduser',
    'password': 'fordpass'
}

def connect():
    return psycopg2.connect(**DB_CONFIG)

def create_tables(conn):
    with conn.cursor() as cur:
        cur.execute(open("schema.sql", "r").read())
    conn.commit()

def insert_sample_data(conn):
    with conn.cursor() as cur:

        clients = [
            ("AutoTrade LLC", "UA12345678901234567890123456", "+380501112233", "Ivan Petrov", "Kharkiv, Shevchenko 10"),
            ("CarService Ltd", "UA22345678901234567890123456", "+380631223344", "Olena Ivanova", "Kyiv, Main 5"),
            ("FleetCo", "UA32345678901234567890123456", "+380671234567", "Petro Shevchenko", "Lviv, Franko 8"),
            ("SpeedyCars", "UA42345678901234567890123456", "+380931234000", "Sofia Bondarenko", "Odesa, Primorsky 1"),
            ("LogiTrans", "UA52345678901234567890123456", "+380501112244", "Denys K", "Dnipro, Central 12"),
            ("Rent&Go", "UA62345678901234567890123456", "+380671112233", "Mariya L", "Zaporizhzhia, Park 3")
        ]
        cur.executemany("""
            INSERT INTO clients(company_name, bank_account, phone, contact_person, address)
            VALUES (%s,%s,%s,%s,%s)
            RETURNING client_id
        """, clients)
        cur.execute("SELECT client_id FROM clients ORDER BY client_id")
        client_ids = [r[0] for r in cur.fetchall()]

        cars = [
            ("fiesta", 12000.00, client_ids[0]),
            ("focus", 18000.00, client_ids[0]),
            ("fusion", 22000.00, client_ids[1]),
            ("mondeo", 25000.00, client_ids[1]),
            ("focus", 19000.00, client_ids[2]),
            ("fiesta", 12500.00, client_ids[3]),
            ("mondeo", 26000.00, client_ids[4]),
            ("fusion", 23000.00, client_ids[5]),
        ]
        cur.executemany("""
            INSERT INTO cars(brand, new_price, client_id) VALUES (%s,%s,%s)
        """, cars)

        cur.execute("SELECT car_id FROM cars ORDER BY car_id")
        car_ids = [r[0] for r in cur.fetchall()]

        repairs = [
            (date(2025,1,10), car_ids[0], 'гарантійний', 50.00, 0.0, 4.0),
            (date(2025,2,15), car_ids[1], 'плановий', 60.00, 5.0, 3.5),
            (date(2025,3,1),  car_ids[2], 'капітальний', 80.00, 10.0, 12.0),
            (date(2025,3,12), car_ids[3], 'гарантійний', 55.00, 0.0, 2.0),
            (date(2025,4,5),  car_ids[4], 'плановий', 65.00, 2.0, 5.0),
            (date(2025,4,20), car_ids[5], 'капітальний', 90.00, 8.0, 20.0),
            (date(2025,5,2),  car_ids[6], 'гарантійний', 50.00, 0.0, 6.0),
            (date(2025,5,10), car_ids[7], 'плановий', 70.00, 3.0, 4.5),
            (date(2025,6,11), car_ids[0], 'капітальний', 85.00, 5.0, 10.0),
            (date(2025,7,1),  car_ids[1], 'плановий', 60.00, 1.0, 2.5),
            (date(2025,7,20), car_ids[2], 'гарантійний', 50.00, 0.0, 3.0),
            (date(2025,8,3), car_ids[3], 'капітальний', 100.00, 10.0, 15.0),
            (date(2025,8,21), car_ids[4], 'гарантійний', 55.00, 0.0, 1.5),
            (date(2025,9,5), car_ids[5], 'плановий', 65.00, 0.0, 6.5),
            (date(2025,9,15), car_ids[6], 'капітальний', 95.00, 7.0, 8.0),
        ]
        cur.executemany("""
            INSERT INTO repairs(start_date, car_id, repair_type, hourly_rate, discount_percent, hours_required)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, repairs)

    conn.commit()

def main():
    conn = connect()
    try:
        create_tables(conn)
        insert_sample_data(conn)
        print("Таблиці створено та наповнено прикладними даними.")
    finally:
        conn.close()

if __name__ == "__main__":
    main()