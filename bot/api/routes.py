"""API маршруты для Mini App"""
from aiohttp import web
from aiohttp.web_request import Request
import json
from bot.database import Database
from bot.config import DATABASE_PATH

db = Database(DATABASE_PATH)


async def get_user_from_request(request: Request) -> dict:
    """Получить пользователя из запроса (по chat_id из заголовков)"""
    chat_id = request.headers.get('X-Chat-Id')
    if not chat_id:
        raise web.HTTPUnauthorized(text=json.dumps({"error": "Unauthorized"}), 
                                   content_type='application/json')
    
    user = await db.get_user_by_chat_id(int(chat_id))
    if not user:
        raise web.HTTPUnauthorized(text=json.dumps({"error": "User not found"}), 
                                   content_type='application/json')
    return user


def check_role(user: dict, allowed_roles: list):
    """Проверить роль пользователя"""
    if user['role'] not in allowed_roles:
        raise web.HTTPForbidden(text=json.dumps({"error": "Forbidden"}), 
                               content_type='application/json')


# API Endpoints

async def api_me(request: Request):
    """Получить информацию о текущем пользователе"""
    user = await get_user_from_request(request)
    return web.json_response({
        "id": user['id'],
        "chat_id": user['chat_id'],
        "username": user['username'],
        "full_name": user['full_name'],
        "role": user['role']
    })


async def api_tasks(request: Request):
    """Получить задачи пользователя"""
    user = await get_user_from_request(request)
    status = request.query.get('status')
    tasks = await db.get_user_tasks(user['id'], status)
    return web.json_response({"tasks": tasks})


async def api_task_complete(request: Request):
    """Завершить задачу"""
    user = await get_user_from_request(request)
    data = await request.json()
    task_id = data.get('task_id')
    
    if not task_id:
        return web.json_response({"error": "task_id required"}, status=400)
    
    success, task_data = await db.complete_task(task_id, user['id'])
    if success:
        # Отправляем уведомление создателю задачи
        try:
            import sys
            if 'bot.main' in sys.modules:
                from bot.main import notification_service
                if notification_service and task_data:
                    await notification_service.notify_task_completed(
                        task_id,
                        task_data.get('creator_chat_id'),
                        task_data.get('title'),
                        task_data.get('assigned_name', 'Сотрудник')
                    )
        except Exception as e:
            print(f"Error sending notification: {e}")
        return web.json_response({"success": True})
    else:
        return web.json_response({"error": "Task not found or already completed"}, status=400)


async def api_create_task(request: Request):
    """Создать задачу (manager/admin)"""
    user = await get_user_from_request(request)
    check_role(user, ['admin', 'manager'])
    
    data = await request.json()
    title = data.get('title')
    description = data.get('description', '')
    task_type = data.get('task_type')
    assigned_to = data.get('assigned_to')
    salary_amount = data.get('salary_amount')
    product_id = data.get('product_id')
    deadline = data.get('deadline')
    
    if not all([title, task_type, assigned_to, salary_amount]):
        return web.json_response({"error": "Missing required fields"}, status=400)
    
    task_id = await db.create_task(
        title=title,
        description=description,
        task_type=task_type,
        assigned_to=assigned_to,
        created_by=user['id'],
        salary_amount=salary_amount,
        product_id=product_id,
        deadline=deadline
    )
    
    # Отправляем уведомление назначенному сотруднику
    try:
        import sys
        if 'bot.main' in sys.modules:
            from bot.main import notification_service
            if notification_service:
                async with aiosqlite.connect(db.db_path) as conn:
                    conn.row_factory = aiosqlite.Row
                    async with conn.execute("SELECT chat_id FROM users WHERE id = ?", (assigned_to,)) as cursor:
                        assigned_row = await cursor.fetchone()
                        if assigned_row:
                            await notification_service.notify_new_task(
                                task_id,
                                assigned_row['chat_id'],
                                title
                            )
    except Exception as e:
        print(f"Error sending notification: {e}")
    
    return web.json_response({"task_id": task_id, "success": True})


async def api_materials(request: Request):
    """Получить все материалы"""
    user = await get_user_from_request(request)
    materials = await db.get_all_materials()
    return web.json_response({"materials": materials})


async def api_material_add(request: Request):
    """Добавить приход материала"""
    user = await get_user_from_request(request)
    check_role(user, ['admin', 'manager', 'master', 'storekeeper'])
    
    data = await request.json()
    material_id = data.get('material_id')
    quantity = data.get('quantity')
    price_per_unit = data.get('price_per_unit')
    notes = data.get('notes', '')
    
    if not all([material_id, quantity, price_per_unit]):
        return web.json_response({"error": "Missing required fields"}, status=400)
    
    transaction_id = await db.add_material_transaction(
        material_id=material_id,
        transaction_type='income',
        quantity=quantity,
        price_per_unit=price_per_unit,
        user_id=user['id'],
        notes=notes
    )
    
    return web.json_response({"transaction_id": transaction_id, "success": True})


async def api_products(request: Request):
    """Получить все товары"""
    user = await get_user_from_request(request)
    products = await db.get_all_products()
    return web.json_response({"products": products})


async def api_product_materials(request: Request):
    """Получить материалы для товара"""
    user = await get_user_from_request(request)
    product_id = int(request.match_info['product_id'])
    materials = await db.get_product_materials(product_id)
    return web.json_response({"materials": materials})


async def api_sales_create(request: Request):
    """Создать продажу"""
    user = await get_user_from_request(request)
    check_role(user, ['admin', 'manager', 'master', 'storekeeper'])
    
    data = await request.json()
    product_id = data.get('product_id')
    product_name = data.get('product_name')
    quantity = data.get('quantity', 1)
    price = data.get('price')
    notes = data.get('notes', '')
    
    if not all([product_name, price]):
        return web.json_response({"error": "Missing required fields"}, status=400)
    
    sale_id = await db.create_sale(
        product_id=product_id,
        product_name=product_name,
        quantity=quantity,
        price=price,
        sold_by=user['id'],
        notes=notes
    )
    
    return web.json_response({"sale_id": sale_id, "success": True})


async def api_salary(request: Request):
    """Получить начисления ЗП"""
    user = await get_user_from_request(request)
    month = request.query.get('month')
    year = request.query.get('year')
    
    accruals = await db.get_user_salary_accruals(
        user['id'],
        int(month) if month else None,
        int(year) if year else None
    )
    return web.json_response({"accruals": accruals})


async def api_analytics(request: Request):
    """Получить аналитику (admin only)"""
    user = await get_user_from_request(request)
    check_role(user, ['admin'])
    
    month = request.query.get('month')
    year = request.query.get('year')
    
    analytics = await db.get_admin_analytics(
        int(month) if month else None,
        int(year) if year else None
    )
    return web.json_response(analytics)


async def api_users(request: Request):
    """Получить всех пользователей (admin/manager)"""
    user = await get_user_from_request(request)
    check_role(user, ['admin', 'manager'])
    
    users = await db.get_all_users()
    return web.json_response({"users": users})


def setup_api_routes(app: web.Application):
    """Настроить API маршруты"""
    # Health check
    from bot.api.health import health_check
    app.router.add_get('/health', health_check)
    
    # API endpoints
    app.router.add_get('/api/me', api_me)
    app.router.add_get('/api/tasks', api_tasks)
    app.router.add_post('/api/tasks/complete', api_task_complete)
    app.router.add_post('/api/tasks/create', api_create_task)
    app.router.add_get('/api/materials', api_materials)
    app.router.add_post('/api/materials/add', api_material_add)
    app.router.add_get('/api/products', api_products)
    app.router.add_get('/api/products/{product_id}/materials', api_product_materials)
    app.router.add_post('/api/sales', api_sales_create)
    app.router.add_get('/api/salary', api_salary)
    app.router.add_get('/api/analytics', api_analytics)
    app.router.add_get('/api/users', api_users)
    
    # CORS middleware для Mini App
    @web.middleware
    async def cors_middleware(request: web.Request, handler):
        if request.method == 'OPTIONS':
            return web.Response(headers={
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type, X-Chat-Id',
            })
        response = await handler(request)
        response.headers['Access-Control-Allow-Origin'] = '*'
        response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
        response.headers['Access-Control-Allow-Headers'] = 'Content-Type, X-Chat-Id'
        return response
    
    app.middlewares.append(cors_middleware)

