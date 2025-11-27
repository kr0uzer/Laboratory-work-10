from django.shortcuts import render
from django.db import connection
from django.http import HttpResponse

def home(request):
    context = {
        'project_name': 'Ford Workshop Management System',
        'student_name': 'Котельницький Денис Сергійович',
        'student_group': 'ІПЗ-23008бск',
    }
    return render(request, 'home.html', context)

def display_tables(request):
    tables_data = {}
    
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM clients ORDER BY client_id")
        clients_columns = [col[0] for col in cursor.description]
        clients_data = cursor.fetchall()
        tables_data['clients'] = {
            'columns': clients_columns,
            'data': clients_data,
            'title': 'Клієнти'
        }
        
        cursor.execute("""
            SELECT c.car_id, c.brand, c.new_price, cl.company_name 
            FROM cars c 
            JOIN clients cl ON c.client_id = cl.client_id 
            ORDER BY c.car_id
        """)
        cars_columns = [col[0] for col in cursor.description]
        cars_data = cursor.fetchall()
        tables_data['cars'] = {
            'columns': cars_columns,
            'data': cars_data,
            'title': 'Автомобілі'
        }
        
        cursor.execute("""
            SELECT r.repair_id, r.start_date, ca.brand, cl.company_name, 
                   r.repair_type, r.hourly_rate, r.discount_percent, r.hours_required
            FROM repairs r 
            JOIN cars ca ON r.car_id = ca.car_id 
            JOIN clients cl ON ca.client_id = cl.client_id 
            ORDER BY r.repair_id
        """)
        repairs_columns = [col[0] for col in cursor.description]
        repairs_data = cursor.fetchall()
        tables_data['repairs'] = {
            'columns': repairs_columns,
            'data': repairs_data,
            'title': 'Ремонти'
        }
    
    context = {
        'project_name': 'Ford Workshop Management System',
        'student_name': 'Котельницький Денис Сергійович',
        'student_group': 'ІПЗ-23008бск',
        'tables_data': tables_data
    }
    return render(request, 'tables.html', context)