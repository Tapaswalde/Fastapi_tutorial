import sqlite3
from schemas.model import ProductCreate, ProductRead


class Database:
    def __init__(self):
        self.conn = sqlite3.connect("products.db", check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS products(
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL
            )        
        """)
        self.conn.commit()

    def create(self, product: ProductCreate) -> ProductRead:
        self.cursor.execute("SELECT MAX(id) FROM products")
        result = self.cursor.fetchone()
        new_id = (result[0] or 0) + 1

        self.cursor.execute(
            """
            INSERT INTO products(id, name, price, stock)
            VALUES(?, ?, ?, ?)
            """,
            (new_id, product.name, product.price, product.stock),
        )

        self.conn.commit()
        return ProductRead(**product.model_dump())

    def get_all(self) -> dict[int,ProductRead]:
        self.cursor.execute("select * from products")
        result=self.cursor.fetchall()
        final = {}
        for row in result:
            final[row[0]] = ProductRead(
                name=row[1],
                price=row[2],
                stock=row[3],
            )
        return final
        
 