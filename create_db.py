import psycopg2

conn = psycopg2.connect(host='localhost', user='postgres', password='melina@55', port=5432, dbname='postgres')
conn.autocommit = True
cur = conn.cursor()
cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", ('student_management_system',))
exists = cur.fetchone()
if not exists:
    cur.execute("CREATE DATABASE student_management_system")
    print('created database student_management_system')
else:
    print('database student_management_system already exists')
conn.close()
