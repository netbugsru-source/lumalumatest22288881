"""Health check endpoint"""
from aiohttp import web


async def health_check(request: web.Request):
    """Health check endpoint для Render"""
    return web.json_response({"status": "ok", "service": "proizvodstvo-bot"})

