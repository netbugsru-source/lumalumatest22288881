"""Работа с базой данных SQLite"""
import aiosqlite
from typing import Optional, List, Dict, Any
from datetime import datetime
from bot.config import DATABASE_PATH


class Database:
    def __init__(self, db_path: str = DATABASE_PATH):
        self.db_path = db_path

    async def init_db(self):
        """Инициализация базы данных - создание всех таблиц"""
        async with aiosqlite.connect(self.db_path) as db:
            # Таблица пользователей
            await db.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chat_id INTEGER UNIQUE NOT NULL,
                    username TEXT,
                    full_name TEXT,
                    role TEXT NOT NULL DEFAULT 'storekeeper',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active INTEGER DEFAULT 1
                )
            """)

            # Таблица материалов
            await db.execute("""
                CREATE TABLE IF NOT EXISTS materials (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    unit TEXT NOT NULL,
                    current_quantity REAL DEFAULT 0,
                    min_quantity REAL DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Таблица товаров
            await db.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Таблица норм расхода материалов на товар
            await db.execute("""
                CREATE TABLE IF NOT EXISTS product_material_norms (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_id INTEGER NOT NULL,
                    material_id INTEGER NOT NULL,
                    quantity REAL NOT NULL,
                    FOREIGN KEY (product_id) REFERENCES products(id),
                    FOREIGN KEY (material_id) REFERENCES materials(id),
                    UNIQUE(product_id, material_id)
                )
            """)

            # Таблица задач
            await db.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    task_type TEXT NOT NULL,
                    assigned_to INTEGER NOT NULL,
                    created_by INTEGER NOT NULL,
                    product_id INTEGER,
                    salary_amount REAL NOT NULL,
                    status TEXT DEFAULT 'pending',
                    deadline DATE,
                    completed_at TIMESTAMP,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (assigned_to) REFERENCES users(id),
                    FOREIGN KEY (created_by) REFERENCES users(id),
                    FOREIGN KEY (product_id) REFERENCES products(id)
                )
            """)

            # Таблица движения материалов (приход/расход)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS material_transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    material_id INTEGER NOT NULL,
                    transaction_type TEXT NOT NULL,
                    quantity REAL NOT NULL,
                    price_per_unit REAL,
                    total_cost REAL,
                    user_id INTEGER NOT NULL,
                    task_id INTEGER,
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (material_id) REFERENCES materials(id),
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (task_id) REFERENCES tasks(id)
                )
            """)

            # Таблица начислений ЗП
            await db.execute("""
                CREATE TABLE IF NOT EXISTS salary_accruals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    task_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    accrued_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id),
                    FOREIGN KEY (task_id) REFERENCES tasks(id)
                )
            """)

            # Таблица продаж
            await db.execute("""
                CREATE TABLE IF NOT EXISTS sales (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_id INTEGER,
                    product_name TEXT,
                    quantity INTEGER DEFAULT 1,
                    price REAL NOT NULL,
                    total_amount REAL NOT NULL,
                    sold_by INTEGER NOT NULL,
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products(id),
                    FOREIGN KEY (sold_by) REFERENCES users(id)
                )
            """)

            await db.commit()

    async def get_user_by_chat_id(self, chat_id: int) -> Optional[Dict[str, Any]]:
        """Получить пользователя по chat_id"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM users WHERE chat_id = ? AND is_active = 1",
                (chat_id,)
            ) as cursor:
                row = await cursor.fetchone()
                return dict(row) if row else None

    async def get_all_users(self) -> List[Dict[str, Any]]:
        """Получить всех пользователей"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM users WHERE is_active = 1 ORDER BY full_name") as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def create_user(self, chat_id: int, username: str = None, 
                         full_name: str = None, role: str = "storekeeper") -> int:
        """Создать нового пользователя"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                """INSERT INTO users (chat_id, username, full_name, role)
                   VALUES (?, ?, ?, ?)""",
                (chat_id, username, full_name, role)
            )
            await db.commit()
            return cursor.lastrowid

    async def get_all_materials(self) -> List[Dict[str, Any]]:
        """Получить все материалы"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM materials ORDER BY name") as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def get_all_products(self) -> List[Dict[str, Any]]:
        """Получить все товары"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("SELECT * FROM products ORDER BY name") as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def get_product_materials(self, product_id: int) -> List[Dict[str, Any]]:
        """Получить материалы для товара"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute("""
                SELECT pmn.*, m.name as material_name, m.unit
                FROM product_material_norms pmn
                JOIN materials m ON pmn.material_id = m.id
                WHERE pmn.product_id = ?
            """, (product_id,)) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def get_user_tasks(self, user_id: int, status: str = None) -> List[Dict[str, Any]]:
        """Получить задачи пользователя"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            query = """
                SELECT t.*, u.full_name as assigned_name, p.name as product_name
                FROM tasks t
                LEFT JOIN users u ON t.assigned_to = u.id
                LEFT JOIN products p ON t.product_id = p.id
                WHERE t.assigned_to = ?
            """
            params = [user_id]
            if status:
                query += " AND t.status = ?"
                params.append(status)
            query += " ORDER BY t.created_at DESC"
            
            async with db.execute(query, params) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def create_task(self, title: str, description: str, task_type: str,
                         assigned_to: int, created_by: int, salary_amount: float,
                         product_id: int = None, deadline: str = None) -> int:
        """Создать задачу"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                INSERT INTO tasks (title, description, task_type, assigned_to, 
                                 created_by, product_id, salary_amount, deadline)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (title, description, task_type, assigned_to, created_by, 
                  product_id, salary_amount, deadline))
            await db.commit()
            return cursor.lastrowid

    async def complete_task(self, task_id: int, user_id: int):
        """Завершить задачу и начислить ЗП. Возвращает (success, task_data)"""
        async with aiosqlite.connect(self.db_path) as db:
            # Получаем задачу с информацией о создателе
            db.row_factory = aiosqlite.Row
            async with db.execute("""
                SELECT t.*, u1.chat_id as creator_chat_id, u1.full_name as creator_name,
                       u2.full_name as assigned_name
                FROM tasks t
                JOIN users u1 ON t.created_by = u1.id
                JOIN users u2 ON t.assigned_to = u2.id
                WHERE t.id = ? AND t.assigned_to = ? AND t.status = 'pending'
            """, (task_id, user_id)) as cursor:
                task = await cursor.fetchone()
                if not task:
                    return False, None
                
                task_dict = dict(task)
                
                # Если это производство товара - списываем материалы
                if task_dict['task_type'] == 'production' and task_dict['product_id']:
                    materials = await self.get_product_materials(task_dict['product_id'])
                    for mat in materials:
                        # Проверяем достаточность материала
                        async with db.execute(
                            "SELECT current_quantity FROM materials WHERE id = ?",
                            (mat['material_id'],)
                        ) as mat_cursor:
                            mat_row = await mat_cursor.fetchone()
                            if mat_row and mat_row[0] < mat['quantity']:
                                return False, None  # Недостаточно материала
                        
                        # Списываем материал
                        await db.execute("""
                            UPDATE materials 
                            SET current_quantity = current_quantity - ?
                            WHERE id = ?
                        """, (mat['quantity'], mat['material_id']))
                        
                        # Записываем транзакцию
                        await db.execute("""
                            INSERT INTO material_transactions 
                            (material_id, transaction_type, quantity, user_id, task_id)
                            VALUES (?, 'expense', ?, ?, ?)
                        """, (mat['material_id'], mat['quantity'], user_id, task_id))
                
                # Обновляем статус задачи
                await db.execute("""
                    UPDATE tasks 
                    SET status = 'completed', completed_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                """, (task_id,))
                
                # Начисляем ЗП
                await db.execute("""
                    INSERT INTO salary_accruals (user_id, task_id, amount)
                    VALUES (?, ?, ?)
                """, (user_id, task_id, task_dict['salary_amount']))
                
                await db.commit()
                return True, task_dict

    async def add_material_transaction(self, material_id: int, transaction_type: str,
                                      quantity: float, price_per_unit: float,
                                      user_id: int, notes: str = None) -> int:
        """Добавить транзакцию материала (приход)"""
        total_cost = quantity * price_per_unit
        async with aiosqlite.connect(self.db_path) as db:
            # Обновляем остаток материала
            if transaction_type == 'income':
                await db.execute("""
                    UPDATE materials 
                    SET current_quantity = current_quantity + ?
                    WHERE id = ?
                """, (quantity, material_id))
            
            # Записываем транзакцию
            cursor = await db.execute("""
                INSERT INTO material_transactions 
                (material_id, transaction_type, quantity, price_per_unit, total_cost, user_id, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (material_id, transaction_type, quantity, price_per_unit, 
                  total_cost, user_id, notes))
            await db.commit()
            return cursor.lastrowid

    async def create_material(self, name: str, unit: str, min_quantity: float = 0) -> int:
        """Создать новый материал"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                INSERT INTO materials (name, unit, min_quantity)
                VALUES (?, ?, ?)
            """, (name, unit, min_quantity))
            await db.commit()
            return cursor.lastrowid

    async def create_product(self, name: str, description: str = None) -> int:
        """Создать новый товар"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                INSERT INTO products (name, description)
                VALUES (?, ?)
            """, (name, description))
            await db.commit()
            return cursor.lastrowid

    async def add_product_material_norm(self, product_id: int, material_id: int, 
                                       quantity: float) -> int:
        """Добавить норму расхода материала на товар"""
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                INSERT OR REPLACE INTO product_material_norms 
                (product_id, material_id, quantity)
                VALUES (?, ?, ?)
            """, (product_id, material_id, quantity))
            await db.commit()
            return cursor.lastrowid

    async def create_sale(self, product_id: int, product_name: str, quantity: int,
                         price: float, sold_by: int, notes: str = None) -> int:
        """Создать продажу"""
        total_amount = quantity * price
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                INSERT INTO sales (product_id, product_name, quantity, price, total_amount, sold_by, notes)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (product_id, product_name, quantity, price, total_amount, sold_by, notes))
            await db.commit()
            return cursor.lastrowid

    async def get_user_salary_accruals(self, user_id: int, month: int = None, 
                                      year: int = None) -> List[Dict[str, Any]]:
        """Получить начисления ЗП пользователя"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            query = """
                SELECT sa.*, t.title as task_title
                FROM salary_accruals sa
                JOIN tasks t ON sa.task_id = t.id
                WHERE sa.user_id = ?
            """
            params = [user_id]
            if month and year:
                query += " AND strftime('%m', sa.accrued_at) = ? AND strftime('%Y', sa.accrued_at) = ?"
                params.extend([f"{month:02d}", str(year)])
            query += " ORDER BY sa.accrued_at DESC"
            
            async with db.execute(query, params) as cursor:
                rows = await cursor.fetchall()
                return [dict(row) for row in rows]

    async def get_admin_analytics(self, month: int = None, year: int = None) -> Dict[str, Any]:
        """Получить аналитику для админа"""
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            
            # Фильтр по дате
            date_filter = ""
            params = []
            if month and year:
                date_filter = "WHERE strftime('%m', created_at) = ? AND strftime('%Y', created_at) = ?"
                params = [f"{month:02d}", str(year)]
            
            # Всего задач
            async with db.execute(
                f"SELECT COUNT(*) as count FROM tasks {date_filter}",
                params
            ) as cursor:
                total_tasks = (await cursor.fetchone())[0]
            
            # Завершенных задач
            async with db.execute(
                f"SELECT COUNT(*) as count FROM tasks WHERE status = 'completed' {date_filter.replace('WHERE', 'AND') if date_filter else 'WHERE'}",
                params if date_filter else []
            ) as cursor:
                completed_tasks = (await cursor.fetchone())[0]
            
            # Затраты на материалы
            async with db.execute(
                f"SELECT SUM(total_cost) as total FROM material_transactions WHERE transaction_type = 'income' {date_filter.replace('WHERE', 'AND') if date_filter else 'WHERE'}",
                params if date_filter else []
            ) as cursor:
                material_costs = (await cursor.fetchone())[0] or 0
            
            # Начисления ЗП
            async with db.execute(
                f"SELECT SUM(amount) as total FROM salary_accruals {date_filter.replace('WHERE', 'AND') if date_filter else 'WHERE'}",
                params if date_filter else []
            ) as cursor:
                salary_total = (await cursor.fetchone())[0] or 0
            
            # Продажи
            async with db.execute(
                f"SELECT SUM(total_amount) as total FROM sales {date_filter.replace('WHERE', 'AND') if date_filter else 'WHERE'}",
                params if date_filter else []
            ) as cursor:
                sales_total = (await cursor.fetchone())[0] or 0
            
            return {
                "total_tasks": total_tasks,
                "completed_tasks": completed_tasks,
                "material_costs": material_costs,
                "salary_total": salary_total,
                "sales_total": sales_total,
                "profit": sales_total - material_costs - salary_total
            }

