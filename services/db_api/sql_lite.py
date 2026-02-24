import aiosqlite

class Database:
    def __init__(self, db_path = "config/main.db"):
        self.db_path = db_path

    async def execute(self, sql, parameters = None, fetchone=False, fetchall=False, commit=False):
        if not parameters:
            parameters = ()

        # Ma'lumotlar bazasiga ulanish
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(sql, parameters)

            data = None
            if fetchone:
                data = await cursor.fetchone()
            if fetchall:
                data = await cursor.fetchall()

            if commit:
                await db.commit()

            return data

    async def init(self):
        await self.execute(
            sql=(
                "CREATE TABLE IF NOT EXISTS products ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT,"
                "category TEXT,"
                "name TEXT,"
                "price REAL,"
                "unit TEXT"
                ")"
            ),
            commit=True,
        )

        await self.execute(
            sql=(
                "CREATE TABLE IF NOT EXISTS cart_items ("
                "user_id INTEGER NOT NULL,"
                "product_id INTEGER NOT NULL,"
                "quantity INTEGER NOT NULL DEFAULT 1,"
                "PRIMARY KEY (user_id, product_id)"
                ")"
            ),
            commit=True,
        )

    async def add_product(self, category: str, name: str, price: float, unit: str):
        await self.execute(
            sql="INSERT INTO products (category, name, price, unit) VALUES (?, ?, ?, ?)",
            parameters=(category, name, price, unit),
            commit=True,
        )

    async def delete_product(self, product_id: int):
        await self.execute(
            sql="DELETE FROM cart_items WHERE product_id = ?",
            parameters=(product_id,),
            commit=True,
        )
        await self.execute(
            sql="DELETE FROM products WHERE id = ?",
            parameters=(product_id,),
            commit=True,
        )

    async def get_products(self):
        return await self.execute(
            sql="SELECT id, category, name, price, unit FROM products ORDER BY id DESC",
            fetchall=True,
        )

    async def add_to_cart(self, user_id: int, product_id: int, quantity: int = 1):
        await self.execute(
            sql=(
                "INSERT INTO cart_items (user_id, product_id, quantity) "
                "VALUES (?, ?, ?) "
                "ON CONFLICT(user_id, product_id) DO UPDATE SET quantity = quantity + excluded.quantity"
            ),
            parameters=(user_id, product_id, quantity),
            commit=True,
        )

    async def clear_cart(self, user_id: int):
        await self.execute(
            sql="DELETE FROM cart_items WHERE user_id = ?",
            parameters=(user_id,),
            commit=True,
        )

    async def get_cart(self, user_id: int):
        return await self.execute(
            sql=(
                "SELECT p.id, p.category, p.name, p.price, p.unit, c.quantity "
                "FROM cart_items c "
                "JOIN products p ON p.id = c.product_id "
                "WHERE c.user_id = ? "
                "ORDER BY p.id DESC"
            ),
            parameters=(user_id,),
            fetchall=True,
        )

DB = Database()