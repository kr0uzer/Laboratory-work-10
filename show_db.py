import psycopg2
from tabulate import tabulate

DB_CONFIG = {
    'host': 'localhost',
    'port': 5436,
    'dbname': 'ford_workshop',
    'user': 'forduser',
    'password': 'fordpass'
}

QUERIES = {
    'all_clients': "SELECT * FROM clients ORDER BY client_id;",
    'all_cars': "SELECT * FROM cars ORDER BY car_id;",
    'all_repairs': "SELECT * FROM repairs ORDER BY repair_id;",
    'warranty_repairs': """
        SELECT c.company_name, a.brand, r.repair_id, r.start_date,
               (r.hourly_rate * r.hours_required) AS cost_without_discount,
               (r.hourly_rate * r.hours_required) * (1 - r.discount_percent/100.0) AS cost_with_discount,
               c.contact_person
        FROM repairs r
        JOIN cars a ON r.car_id = a.car_id
        JOIN clients c ON a.client_id = c.client_id
        WHERE r.repair_type = 'гарантійний'
        ORDER BY c.contact_person;
    """,
    'cost_per_car': """
        SELECT a.car_id, a.brand, c.company_name,
               SUM(r.hourly_rate * r.hours_required) AS total_cost_without_discount,
               SUM((r.hourly_rate * r.hours_required) * (1 - r.discount_percent/100.0)) AS total_cost_with_discount
        FROM cars a
        JOIN repairs r ON a.car_id = r.car_id
        JOIN clients c ON a.client_id = c.client_id
        GROUP BY a.car_id, a.brand, c.company_name
        ORDER BY a.car_id;
    """,
    'repairs_by_brand': """
        SELECT r.*, a.brand, c.company_name
        FROM repairs r
        JOIN cars a ON r.car_id = a.car_id
        JOIN clients c ON a.client_id = c.client_id
        WHERE a.brand = %s
        ORDER BY r.start_date;
    """,
    'total_paid_per_client': """
        SELECT c.client_id, c.company_name,
               SUM((r.hourly_rate * r.hours_required) * (1 - r.discount_percent/100.0)) AS total_paid
        FROM clients c
        JOIN cars a ON c.client_id = a.client_id
        JOIN repairs r ON a.car_id = r.car_id
        GROUP BY c.client_id, c.company_name
        ORDER BY total_paid DESC;
    """,
    'repair_counts_per_client': """
        SELECT c.client_id, c.company_name,
           SUM(CASE WHEN r.repair_type = 'гарантійний' THEN 1 ELSE 0 END) AS warranty_cnt,
           SUM(CASE WHEN r.repair_type = 'плановий' THEN 1 ELSE 0 END) AS planned_cnt,
           SUM(CASE WHEN r.repair_type = 'капітальний' THEN 1 ELSE 0 END) AS capital_cnt
        FROM clients c
        JOIN cars a ON c.client_id = a.client_id
        JOIN repairs r ON a.car_id = r.car_id
        GROUP BY c.client_id, c.company_name
        ORDER BY c.company_name;
    """,
    'repairs_count_per_brand': """
        SELECT a.brand, COUNT(r.*) AS repairs_count
        FROM cars a
        LEFT JOIN repairs r ON a.car_id = r.car_id
        GROUP BY a.brand
        ORDER BY a.brand;
    """
}

def print_query(conn, name, query, params=None):
    with conn.cursor() as cur:
        cur.execute(query, params) if params else cur.execute(query)
        rows = cur.fetchall()
        headers = [desc[0] for desc in cur.description] if cur.description else []
        print(f"\n=== {name} ===")
        if rows:
            print(tabulate(rows, headers=headers, tablefmt="grid", numalign="right", stralign="left"))
        else:
            print("(порожньо)")

def print_table_struct(conn, table_name):
    with conn.cursor() as cur:
        cur.execute("""
            SELECT column_name, data_type, is_nullable, character_maximum_length
            FROM information_schema.columns
            WHERE table_schema = 'public' AND table_name = %s
            ORDER BY ordinal_position;
        """, (table_name,))
        rows = cur.fetchall()
        print(f"\n--- Структура таблиці {table_name} ---")
        print(tabulate(rows, headers=["column_name","data_type","is_nullable","max_length"], tablefmt="grid"))

def main():
    conn = psycopg2.connect(**DB_CONFIG)
    try:
        for t in ['clients','cars','repairs']:
            print_table_struct(conn, t)

        print_query(conn, "Clients (всі)", QUERIES['all_clients'])
        print_query(conn, "Cars (всі)", QUERIES['all_cars'])
        print_query(conn, "Repairs (всі)", QUERIES['all_repairs'])

        print_query(conn, "Гарантійні ремонти (sorted by client)", QUERIES['warranty_repairs'])
        print_query(conn, "Вартість ремонту по авто (with discount)", QUERIES['cost_per_car'])

        brand = 'focus'
        print_query(conn, f"Ремонти по бренду = {brand}", QUERIES['repairs_by_brand'], (brand,))

        print_query(conn, "Сума, сплачена кожним клієнтом", QUERIES['total_paid_per_client'])
        print_query(conn, "Кількість типів ремонту по клієнту", QUERIES['repair_counts_per_client'])
        print_query(conn, "Кількість ремонтів по марці авто", QUERIES['repairs_count_per_brand'])
    finally:
        conn.close()

if __name__ == "__main__":
    main()
