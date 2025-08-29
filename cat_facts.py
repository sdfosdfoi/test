#!/usr/bin/env python3
"""
Скрипт для работы с публичным API фактов о котах (https://catfact.ninja/)

Выполняет следующие действия:
1. Получает первую страницу фактов
2. Вычисляет номер последней страницы
3. Получает данные с последней страницы
4. Находит и выводит самый короткий факт с последней страницы
"""

import requests
import json
import math
import sys


class CatFactsAPI:
    """Класс для работы с Cat Facts API"""
    
    BASE_URL = "https://catfact.ninja"
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Cat Facts Script/1.0'
        })
    
    def get_facts_page(self, page=1):
        """
        Получает страницу с фактами
        
        Args:
            page (int): Номер страницы (по умолчанию 1)
            
        Returns:
            dict: Ответ API или None в случае ошибки
        """
        try:
            url = f"{self.BASE_URL}/facts"
            params = {'page': page}
            
            print(f"Запрос к {url} (страница {page})...")
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"Ошибка при запросе к API: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"Ошибка при парсинге JSON: {e}")
            return None
    
    def calculate_last_page(self, total, per_page):
        """
        Вычисляет номер последней страницы
        
        Args:
            total (int): Общее количество фактов
            per_page (int): Количество фактов на странице
            
        Returns:
            int: Номер последней страницы
        """
        return math.ceil(total / per_page)
    
    def find_shortest_fact(self, facts):
        """
        Находит самый короткий факт из списка
        
        Args:
            facts (list): Список фактов
            
        Returns:
            dict: Самый короткий факт или None если список пуст
        """
        if not facts:
            return None
            
        return min(facts, key=lambda fact: len(fact['fact']))


def main():
    """Основная функция скрипта"""
    
    print("=== Скрипт для получения фактов о котах ===\n")
    
    api = CatFactsAPI()
    
    # Шаг 1: Получаем первую страницу
    print("Шаг 1: Получение первой страницы фактов...")
    first_page = api.get_facts_page(1)
    
    if not first_page:
        print("Не удалось получить первую страницу. Завершение работы.")
        sys.exit(1)
    
    # Шаг 2: Извлекаем информацию о пагинации
    total_facts = first_page.get('total', 0)
    per_page = first_page.get('per_page', 0)
    current_page = first_page.get('current_page', 1)
    
    print(f"Получена информация:")
    print(f"  - Всего фактов: {total_facts}")
    print(f"  - Фактов на странице: {per_page}")
    print(f"  - Текущая страница: {current_page}")
    
    if total_facts == 0 or per_page == 0:
        print("Некорректные данные пагинации. Завершение работы.")
        sys.exit(1)
    
    # Шаг 3: Вычисляем номер последней страницы
    last_page_num = api.calculate_last_page(total_facts, per_page)
    print(f"  - Последняя страница: {last_page_num}\n")
    
    # Шаг 4: Получаем данные с последней страницы
    print(f"Шаг 2: Получение последней страницы (#{last_page_num})...")
    last_page = api.get_facts_page(last_page_num)
    
    if not last_page:
        print("Не удалось получить последнюю страницу. Завершение работы.")
        sys.exit(1)
    
    facts_on_last_page = last_page.get('data', [])
    print(f"На последней странице найдено {len(facts_on_last_page)} фактов\n")
    
    if not facts_on_last_page:
        print("На последней странице нет фактов. Завершение работы.")
        sys.exit(1)
    
    # Шаг 5: Находим самый короткий факт
    print("Шаг 3: Поиск самого короткого факта на последней странице...")
    shortest_fact = api.find_shortest_fact(facts_on_last_page)
    
    if shortest_fact:
        fact_text = shortest_fact['fact']
        fact_length = len(fact_text)
        
        print(f"\n=== РЕЗУЛЬТАТ ===")
        print(f"Самый короткий факт с последней страницы ({fact_length} символов):")
        print(f"\n\"{fact_text}\"")
        print("\n" + "="*50)
    else:
        print("Не удалось найти факты на последней странице.")
        sys.exit(1)


if __name__ == "__main__":
    main()
