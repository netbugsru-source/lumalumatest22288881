"""Сервис уведомлений"""
from aiogram import Bot
from bot.database import Database
from datetime import datetime, timedelta
import asyncio


class NotificationService:
    def __init__(self, bot: Bot, db: Database):
        self.bot = bot
        self.db = db

    async def notify_new_task(self, task_id: int, assigned_chat_id: int, task_title: str):
        """Уведомить о новой задаче"""
        try:
            await self.bot.send_message(
                assigned_chat_id,
                f"📋 Новая задача: {task_title}\n\n"
                f"Используйте /app для просмотра деталей"
            )
        except Exception as e:
            print(f"Error sending notification: {e}")

    async def notify_task_completed(self, task_id: int, creator_chat_id: int, task_title: str, user_name: str):
        """Уведомить о завершении задачи"""
        try:
            await self.bot.send_message(
                creator_chat_id,
                f"✅ Задача выполнена: {task_title}\n\n"
                f"Выполнил: {user_name}"
            )
        except Exception as e:
            print(f"Error sending notification: {e}")

    async def notify_low_material(self, material_id: int, material_name: str, current_quantity: float, unit: str):
        """Уведомить о низком остатке материала"""
        try:
            # Получаем всех админов и менеджеров
            users = await self.db.get_all_users()
            admin_users = [u for u in users if u['role'] in ['admin', 'manager']]
            
            for user in admin_users:
                try:
                    await self.bot.send_message(
                        user['chat_id'],
                        f"⚠️ Низкий остаток материала!\n\n"
                        f"Материал: {material_name}\n"
                        f"Остаток: {current_quantity} {unit}\n\n"
                        f"Необходимо пополнить склад."
                    )
                except Exception as e:
                    print(f"Error sending notification to {user['chat_id']}: {e}")
        except Exception as e:
            print(f"Error in notify_low_material: {e}")

    async def notify_overdue_task(self, task_id: int, assigned_chat_id: int, task_title: str, deadline: str):
        """Уведомить о просроченной задаче"""
        try:
            await self.bot.send_message(
                assigned_chat_id,
                f"⏰ Просрочена задача: {task_title}\n\n"
                f"Срок выполнения: {deadline}\n\n"
                f"Пожалуйста, завершите задачу."
            )
        except Exception as e:
            print(f"Error sending notification: {e}")

    async def check_overdue_tasks(self):
        """Проверить просроченные задачи"""
        try:
            import aiosqlite
            async with aiosqlite.connect(self.db.db_path) as db:
                # Получаем просроченные задачи
                today = datetime.now().date()
                async with db.execute("""
                    SELECT t.*, u.chat_id as assigned_chat_id
                    FROM tasks t
                    JOIN users u ON t.assigned_to = u.id
                    WHERE t.status = 'pending' 
                    AND t.deadline < ?
                    AND t.deadline IS NOT NULL
                """, (today,)) as cursor:
                    tasks = await cursor.fetchall()
                    
                    for task in tasks:
                        await self.notify_overdue_task(
                            task['id'],
                            task['assigned_chat_id'],
                            task['title'],
                            task['deadline']
                        )
        except Exception as e:
            print(f"Error checking overdue tasks: {e}")

    async def check_low_materials(self):
        """Проверить материалы с низким остатком"""
        try:
            materials = await self.db.get_all_materials()
            for material in materials:
                if material['current_quantity'] <= material['min_quantity'] and material['min_quantity'] > 0:
                    await self.notify_low_material(
                        material['id'],
                        material['name'],
                        material['current_quantity'],
                        material['unit']
                    )
        except Exception as e:
            print(f"Error checking low materials: {e}")

    async def start_daily_checks(self):
        """Запустить ежедневные проверки"""
        while True:
            try:
                await self.check_overdue_tasks()
                await self.check_low_materials()
                # Проверяем раз в час
                await asyncio.sleep(3600)
            except Exception as e:
                print(f"Error in daily checks: {e}")
                await asyncio.sleep(3600)

