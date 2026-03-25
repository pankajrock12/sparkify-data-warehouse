import psycopg2
from sql_queries import create_table_queries, drop_table_queries

def main():
    conn = psycopg2.connect("host=YOUR_HOST dbname=dev user=awsuser password=YOUR_PASSWORD port=5439")
    cur = conn.cursor()

    for query in drop_table_queries:
        cur.execute(query)
        conn.commit()

    for query in create_table_queries:
        cur.execute(query)
        conn.commit()

    conn.close()

if __name__ == "__main__":
    main()
