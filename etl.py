import psycopg2

def load_staging_tables(cur, conn):
    cur.execute("""
    COPY staging_events FROM 's3://udacity-dend/log_data'
    IAM_ROLE 'YOUR_IAM_ROLE'
    FORMAT AS JSON 's3://udacity-dend/log_json_path.json';
    """)
    conn.commit()

def main():
    conn = psycopg2.connect("host=YOUR_HOST dbname=dev user=awsuser password=YOUR_PASSWORD port=5439")
    cur = conn.cursor()

    load_staging_tables(cur, conn)

    conn.close()

if __name__ == "__main__":
    main()
