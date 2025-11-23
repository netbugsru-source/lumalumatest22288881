#!/bin/bash
# Build script for Render.com
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Initializing database..."
python -c "import asyncio; from bot.database import Database; asyncio.run(Database().init_db())"

echo "Build complete!"

