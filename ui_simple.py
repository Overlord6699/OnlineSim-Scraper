#!/usr/bin/env python3
import os
import sys
from tabulate import tabulate
from colorama import init, Fore, Style
from onlinesim_api import OnlineSimAPI

init(autoreset=True)


class SimpleUI:
    def __init__(self):
        self.api = OnlineSimAPI()
        self.running = True
        self.countries_cache = None

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        self.clear_screen()
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'OnlineSim Scraper - Interactive UI':^70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")

    def show_main_menu(self):
        self.print_header()

        print(f"{Fore.YELLOW}Главное меню:{Style.RESET_ALL}\n")
        print("1. Показать все страны")
        print("2. Показать все тарифы")
        print("3. Показать тарифы для страны")
        print("4. Найти самые дешевые варианты")
        print("5. Найти дешевые варианты для страны")
        print("0. Выход")
        print()

        try:
            choice = input(f"{Fore.CYAN}Выберите действие (0-5): {Style.RESET_ALL}")
            return choice.strip()
        except (KeyboardInterrupt, EOFError):
            return '0'

    def get_countries(self):
        if self.countries_cache is None:
            print(f"{Fore.YELLOW}Загрузка списка стран...{Style.RESET_ALL}")
            self.countries_cache = self.api.get_all_countries()
        return self.countries_cache

    def select_country(self):
        countries = self.get_countries()

        if not countries:
            print(f"{Fore.RED}Не удалось загрузить список стран{Style.RESET_ALL}")
            input("\nНажмите Enter для продолжения...")
            return None

        print(f"\n{Fore.YELLOW}Доступные страны:{Style.RESET_ALL}\n")

        # Показываем страны с номерами
        for idx, country in enumerate(countries, 1):
            name = country.get('name', 'Unknown')
            code = country.get('code', '?')
            country_id = country.get('id', '').replace('_', '')
            print(f"{idx:3}. {name} (код: {code}, ID: {country_id})")

        print(f"\n  0. Назад")
        print()

        try:
            choice = input(f"{Fore.CYAN}Выберите страну (0-{len(countries)}): {Style.RESET_ALL}")
            choice_num = int(choice.strip())

            if choice_num == 0:
                return None
            if 1 <= choice_num <= len(countries):
                return countries[choice_num - 1]['id'].replace('_', '')
            else:
                print(f"{Fore.RED}Неверный выбор{Style.RESET_ALL}")
                input("\nНажмите Enter для продолжения...")
                return None
        except (ValueError, KeyboardInterrupt, EOFError):
            return None

    def select_top_count(self):
        print(f"\n{Fore.YELLOW}Сколько результатов показать?{Style.RESET_ALL}\n")
        print("1. 5 результатов")
        print("2. 10 результатов")
        print("3. 15 результатов")
        print("4. 20 результатов")
        print("5. Все результаты")
        print()

        try:
            choice = input(f"{Fore.CYAN}Выберите (1-5): {Style.RESET_ALL}")
            choice_map = {'1': 5, '2': 10, '3': 15, '4': 20, '5': 999}
            return choice_map.get(choice.strip(), 10)
        except (KeyboardInterrupt, EOFError):
            return 10

    def select_availability_filter(self):
        print(f"\n{Fore.YELLOW}Показывать:{Style.RESET_ALL}\n")
        print("1. Только доступные в наличии (count > 0) - РЕКОМЕНДУЕТСЯ")
        print("2. Все варианты (включая недоступные)")
        print()

        try:
            choice = input(f"{Fore.CYAN}Выберите (1-2): {Style.RESET_ALL}")
            return choice.strip() == '1'
        except (KeyboardInterrupt, EOFError):
            return True  # По умолчанию только доступные

    def show_countries(self):
        self.print_header()
        print(f"{Fore.CYAN}Загрузка списка стран...{Style.RESET_ALL}\n")

        countries = self.get_countries()

        if not countries:
            print(f"{Fore.RED}Не удалось загрузить список стран{Style.RESET_ALL}")
        else:
            table_data = [
                [country['id'].replace('_', ''), country['name'], country['code']]
                for country in countries
            ]

            print(f"{Fore.GREEN}Доступные страны:{Style.RESET_ALL}\n")
            print(tabulate(
                table_data,
                headers=['ID', 'Название страны', 'Код'],
                tablefmt='grid'
            ))
            print(f"\n{Fore.YELLOW}Всего стран: {len(countries)}{Style.RESET_ALL}")

        input(f"\n{Fore.CYAN}Нажмите Enter для возврата в меню...{Style.RESET_ALL}")

    def show_tariffs(self, country_id=None):
        self.print_header()

        if country_id:
            print(f"{Fore.CYAN}Загрузка тарифов для страны {country_id}...{Style.RESET_ALL}\n")
            data = self.api.get_tariffs(country=int(country_id))
        else:
            print(f"{Fore.CYAN}Загрузка всех тарифов...{Style.RESET_ALL}\n")
            data = self.api.get_tariffs()

        services = self.api.parse_services(data)

        if not services:
            print(f"{Fore.RED}Тарифы не найдены{Style.RESET_ALL}")
        else:
            table_data = [
                [
                    service['id'],
                    service['service'],
                    f"{service['price']:.2f}",
                    service['count'],
                    service['extend'],
                    'Да' if service['confirm'] else 'Нет'
                ]
                for service in services
            ]

            print(f"{Fore.GREEN}Доступные тарифы:{Style.RESET_ALL}\n")
            print(tabulate(
                table_data,
                headers=['ID', 'Тариф', 'Цена ($)', 'Доступно', 'Продление (дней)', 'Подтверждение'],
                tablefmt='grid'
            ))
            print(f"\n{Fore.YELLOW}Всего тарифов: {len(services)}{Style.RESET_ALL}")

        input(f"\n{Fore.CYAN}Нажмите Enter для возврата в меню...{Style.RESET_ALL}")

    def show_cheapest(self, country_id=None):
        self.print_header()

        top_count = self.select_top_count()
        only_available = self.select_availability_filter()

        self.print_header()

        if country_id:
            print(f"{Fore.CYAN}Поиск {top_count} самых дешевых вариантов для страны {country_id}...{Style.RESET_ALL}\n")
            services = self.api.get_cheapest_services(country=int(country_id), top_n=top_count, only_available=only_available)
        else:
            print(f"{Fore.CYAN}Поиск {top_count} самых дешевых вариантов среди всех стран...{Style.RESET_ALL}\n")
            services = self.api.get_cheapest_services(top_n=top_count, only_available=only_available)

        if not services:
            print(f"{Fore.RED}Тарифы не найдены или нет доступных в наличии{Style.RESET_ALL}")
            if only_available:
                print(f"{Fore.YELLOW}Попробуйте выбрать 'Все варианты' чтобы увидеть недоступные{Style.RESET_ALL}")
        else:
            # Проверяем есть ли информация о странах (поиск по всем странам)
            has_countries = 'country_name' in services[0] if services else False

            if has_countries:
                table_data = [
                    [
                        idx + 1,
                        service.get('country_name', 'N/A'),
                        service['service'],
                        f"${service['price']:.2f}",
                        service['count'],
                        service['extend'],
                        'Да' if service['confirm'] else 'Нет'
                    ]
                    for idx, service in enumerate(services)
                ]
                headers = ['#', 'Страна', 'Тариф', 'Цена', 'В наличии', 'Продление (дней)', 'Подтв.']
            else:
                table_data = [
                    [
                        idx + 1,
                        service['service'],
                        f"${service['price']:.2f}",
                        service['count'],
                        service['extend'],
                        'Да' if service['confirm'] else 'Нет'
                    ]
                    for idx, service in enumerate(services)
                ]
                headers = ['#', 'Тариф', 'Цена', 'В наличии', 'Продление (дней)', 'Подтверждение']

            print(f"{Fore.GREEN}Самые дешевые варианты:{Style.RESET_ALL}\n")
            print(tabulate(
                table_data,
                headers=headers,
                tablefmt='grid'
            ))

            if services:
                min_price = services[0]['price']
                max_price = services[-1]['price']
                print(f"\n{Fore.YELLOW}Диапазон цен: ${min_price:.2f} - ${max_price:.2f}{Style.RESET_ALL}")

        input(f"\n{Fore.CYAN}Нажмите Enter для возврата в меню...{Style.RESET_ALL}")

    def run(self):
        while self.running:
            choice = self.show_main_menu()

            if choice == '0':
                self.print_header()
                print(f"{Fore.GREEN}Спасибо за использование OnlineSim Scraper!{Style.RESET_ALL}")
                print(f"{Fore.CYAN}До свидания!{Style.RESET_ALL}\n")
                self.running = False

            elif choice == '1':
                self.show_countries()

            elif choice == '2':
                self.show_tariffs()

            elif choice == '3':
                self.print_header()
                country_id = self.select_country()
                if country_id:
                    self.show_tariffs(country_id)

            elif choice == '4':
                self.show_cheapest()

            elif choice == '5':
                self.print_header()
                country_id = self.select_country()
                if country_id:
                    self.show_cheapest(country_id)

            else:
                print(f"{Fore.RED}Неверный выбор. Попробуйте снова.{Style.RESET_ALL}")
                input(f"\n{Fore.CYAN}Нажмите Enter для продолжения...{Style.RESET_ALL}")


def main():
    try:
        ui = SimpleUI()
        ui.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Программа прервана пользователем{Style.RESET_ALL}")
        print(f"{Fore.CYAN}До свидания!{Style.RESET_ALL}\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}Ошибка: {e}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == '__main__':
    main()
