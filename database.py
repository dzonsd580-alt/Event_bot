import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()


conn=None

async def connect():
    global conn
    try:
        conn=await asyncpg.create_pool(
        database=os.getenv('DATABASE'),
        password=os.getenv('PASSWORD'),
        user=os.getenv('USER'),
        port=5432,
        host='localhost'
    )
        print('Database connected!!!')
    except Exception as e:
        print(e,'Db not connected')

# async def create_table():
#     try: 
#         await conn.execute('''
# Create table if not exists products(
# id serial primary key,
# title varchar(255) not null,
# category varchar(255) not null,
# price numeric(10,2) not null,
# photo_id varchar(255)
# );

# create table if not exists orders(
# id serial primary key,
# user_tg_id bigint not null,
# product_id int references products(id),
# ordered_at timestamp default now()
# );
# ''')
#         print('Table created')
#     except Exception as e:
#         print(e,'<Table didnt created>')


# async def add_item(title,category,price,photo_id):
#     try:
#         await conn.execute('Insert into products(title,category,price,photo_id) values($1,$2,$3,$4)',title,category,price,photo_id)
#         print('Product added')
#         return True
#     except Exception as e:
#         print(e,'product didnt created')
#         return False


# async def show_items():
#     try:
#         return await conn.fetch('''select * from products''')
#     except Exception as e:
#         print(e,'error in show')
#         return False

# async def show_item_by_id(id):
#     try:
#         return await conn.fetchrow('''Select * from products where id =$1''',id)
        
#     except Exception as e:
#         print(e, 'smth went wrong in show by id')
#         return False

# async def ordered_product(user_tg_id,product_id):
#     try:
#         res= await conn.execute('''insert into orders(user_tg_id,product_id) values($1,$2)''',user_tg_id,product_id) 
#         print('Order added')
#         return res
#     except Exception as e:
#         print(e,'order dont added')
#         return



# async def ordered(user_tg_id):
#     try:
#         product= await conn.fetch('''Select p.title , p.price from products p
#         join orders o on o.product_id = p.id
#         where o.user_tg_id = $1
#         order by ordered_at desc'''
#                                   ,user_tg_id)
#         return product
#     except Exception as e:
#         print(e,'Didnt added')
#         return



# async def create_table():
#     try:
#         await conn.execute('''
# create table if not exists (
# id serial primary key,
# title varchar(255),
# description text,
# ticket_price numeric(10,2)
# );



# create table if not exists Booking(
# id serial primary key,
# tg_id bigint not null,
# event_id int references events(id),
# full_name varchar(255),
# phone varchar(255) not null
# );
# ''')
#         print('Table created')
#     except Exception as e:
#         print(e,'Table dint created')

# async def add_event(title,description,ticket_price):
#     try:    
#         await conn.execute('''insert into events(title,description,ticket_price) values($1,$2,$3)''',title,description,ticket_price)
#         print('Sended to db')
#         return True
#     except Exception as e:
#         print(e,'<Didnt sended>')
#         return False

# async def show_events():
#     try:
#         return await conn.fetch('select * from events')
#     except Exception as e:
#         print(e,'error in show_events')

# async def mini_registration(full_name, phone):
#     try:
#         await conn.execute('insert into booking(full_name ,phone) values($1,$2)',full_name,phone)
#         print('Booking accepted')
#     except Exception as e:
#         print(e,'Didnt accepted')

        




async def create_table():
    try:
        await conn.execute('''
create table if not exists vacancy(
id serial primary key,
title varchar(255),
company varchar(255),
salary numeric(10,2)
);


create table if not exists application(
id serial primary key,
tg_id bigint not null,
vacancy_id int references vacancy(id),
full_name varchar(255),
phone varchar(255)
);

''')
        print('Table created')
    except Exception as e:
        print(e,'table didnt created')

async def add_vacancy(title,company,salary):
    try:
        await conn.execute('insert into vacancy(title,company,salary) values($1,$2,$3)',title,company,salary)
        print('vacancy added')
        return True
    except Exception as e:
        print(e,'dont added')
        return False


async def vacancies():
    try:
        return await conn.fetch('select * from vacancy')
    except Exception as e:
        print(e,'Cant show the vacancy')
        return False

async def vacancy_byid(id):
    try:
        return await conn.fetchrow('select * from vacancy where id = $1',id)
    except Exception as e:
        print(e,'<Smth go wrong in take by id>')

async def send_to_application(tg_id,full_name,phone,vacancy_id):
    try:
        await conn.execute('insert into application(tg_id,full_name,phone,vacancy_id) values($1,$2,$3,$4)',tg_id,full_name,phone,vacancy_id)
        print('Sended to application')
        return True
    except Exception as e:
        print(e,'smth go wrong in send to app')
        return False

async def app():
    try:
        await conn.fetch('select * from application')
        print('getted')
        return True
    except Exception as e:
        print(e,'not getted')
        return False
