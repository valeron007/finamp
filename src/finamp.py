import psycopg2
import os
from src.config import load_config


class Finamp:
    
    def __init__(self):                
        try:    
            self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))            
            config = load_config(filename=self.base_dir + '/src/database.ini')
            with psycopg2.connect(**config) as conn:
                with conn.cursor() as cur:
                    self.create_products(cur)
                    self.create_customers(cur)
                    self.create_orders(cur)                    
                    self.create_order_items(cur)
                    self.fill_data(cur)
                    
        except (psycopg2.DatabaseError, Exception) as error:
            print(error)
            
    def fill_data(self, cur):
        sql = """
            INSERT INTO customers (first_name, last_name, age)
            VALUES 
            ('John', 'Ivanov', 30),
            ('Valeron', 'Sidorov', 24),
            ('Semen', 'Petrov', 20),
            ('Иван', 'Ivanov', 18),
            ('Анна', 'Slepakova', 33);
            
            INSERT INTO products (name, category, price)
            VALUES 
            ('Asus Dexp 1', 'notebook', 120),
            ('Iphone X', 'smartphone', 12000),
            ('Iphone 11', 'smartphone', 125.5),
            ('Iphone 12', 'smartphone', 500),
            ('Iphone 13', 'smartphone', 400),
            ('Iphone 13', 'smartphone', 500),
            ('Hartens 24', 'monitor', 1200),
            ('Hartens 27', 'monitor', 1500);
            
            INSERT INTO orders (order_date, customer_id, total_amount)
            VALUES 
            ('2025-08-16 22:41:00', 1, 3200),
            ('2025-08-16 22:41:00', 2, 2500),
            ('2025-08-16 22:41:00', 3, 2450),
            ('2025-08-16 22:41:00', 1, 1000),
            ('2025-08-16 22:41:00', 4, 3000),
            ('2025-08-17 22:41:00', 2, 1200),
            ('2025-08-17 22:41:00', 2, 1300),
            ('2025-08-18 22:41:00', 2, 500),
            ('2025-08-18 22:41:00', 3, 100);
            
            INSERT INTO order_items (order_id, product_id, quantity)
            VALUES 
            (1, 1, 5),
            (1, 2, 2),
            (1, 2, 3),
            (2, 1, 5),
            (2, 1, 1),
            (3, 2, 2),
            (3, 3, 3),
            (3, 4, 3);            
            """
        
        cur.execute(sql)                
        
            
    def create_products(self, cur):
        table_sql = """
            CREATE TABLE IF NOT EXISTS products (
                id              Serial PRIMARY KEY,
                name            varchar(80),
                category        varchar(80),
                price           numeric(10, 2)
            );    
        """
                
        cur.execute(table_sql)                
    
    def create_customers(self, cur):
        table_sql = """
            CREATE TABLE IF NOT EXISTS customers (
                id              Serial PRIMARY KEY,
                first_name      varchar(80),
                last_name       varchar(80),
                age             integer
            );    
        """
                
        cur.execute(table_sql)
    
    def create_orders(self, cur):
        table_sql = """
            CREATE TABLE IF NOT EXISTS orders (
                id              Serial PRIMARY KEY,
                order_date      TIMESTAMP,
                total_amount    numeric(10,2),                
                customer_id     integer,
                CONSTRAINT fk_order_customer
                FOREIGN KEY (customer_id)
                REFERENCES customers(id)
                ON DELETE SET NULL -- Optional: action on parent row deletion,
            );    
        """
                
        cur.execute(table_sql)
    
    def create_order_items(self, cur):
        table_sql = """
            CREATE TABLE IF NOT EXISTS order_items (
                id              Serial PRIMARY KEY,     
                quantity        integer,           
                order_id        integer,
                product_id      integer,                
                CONSTRAINT fk_order_item_product
                FOREIGN KEY (product_id)
                REFERENCES products(id)
                ON DELETE SET NULL -- Optional: action on parent row deletion
            );    
            
            alter table order_items 
            add constraint fk_order_item_orders
            foreign key (order_id) 
            REFERENCES orders (id);            
        """
                
        cur.execute(table_sql)


    