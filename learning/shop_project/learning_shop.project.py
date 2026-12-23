from db import get_connection
def low_stock(conn, limit):
    sql="""
        SELECT product_name,stock
        from products
        where stock<%s
        order by stock asc,product_name asc;
        """
    cursor= conn.cursor()
    cursor.execute(sql, (limit,))
    result=cursor.fetchall()
    cursor.close()
    return result
if __name__ == "__main__":
    with get_connection() as conn:
        rows = low_stock(conn, 20)
        print(rows)