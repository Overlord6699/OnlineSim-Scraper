#!/bin/bash

# Примеры использования OnlineSim Scraper

echo "========================================="
echo "OnlineSim Scraper - Примеры использования"
echo "========================================="
echo ""

echo "1. Показать справку:"
echo "   python main.py help-info"
echo ""

echo "2. Показать все доступные страны:"
echo "   python main.py countries"
echo ""

echo "3. Показать все тарифы:"
echo "   python main.py tariffs"
echo ""

echo "4. Показать тарифы для конкретной страны (например, Ireland - ID 353):"
echo "   python main.py tariffs --country 353"
echo ""

echo "5. Показать 10 самых дешевых вариантов:"
echo "   python main.py cheapest"
echo ""

echo "6. Показать 5 самых дешевых вариантов:"
echo "   python main.py cheapest --top 5"
echo ""

echo "7. Показать самые дешевые варианты для конкретной страны:"
echo "   python main.py cheapest --country 353 --top 10"
echo ""

echo "8. Использование с явно указанными учетными данными:"
echo "   python main.py --user-id YOUR_ID --api-key YOUR_KEY countries"
echo ""

echo "========================================="
echo "Для работы с полным функционалом установите переменные окружения:"
echo "   export ONLINESIM_USER_ID=your_user_id"
echo "   export ONLINESIM_API_KEY=your_api_key"
echo "========================================="
