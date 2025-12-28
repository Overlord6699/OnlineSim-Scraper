#!/usr/bin/env python3
import os
import sys
import inquirer
from inquirer.themes import GreenPassion
from tabulate import tabulate
from colorama import init, Fore, Style
from onlinesim_api import OnlineSimAPI

# Исправление кодировки для Windows
if sys.platform == 'win32':
    import locale
    import codecs
    sys.stdout = codecs.getwriter(locale.getpreferredencoding())(sys.stdout.detach())
    # Попытка установить UTF-8
    try:
        os.system('chcp 65001 >nul 2>&1')
    except:
        pass

init(autoreset=True)


class OnlineSimUI:
    def __init__(self):
        self.api = OnlineSimAPI()
        self.running = True
        self.countries_cache = None

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self):
        self.clear_screen()
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'':^70}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{'OnlineSim Scraper':^70}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{'Interactive Terminal UI':^70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'':^70}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*70}{Style.RESET_ALL}\n")

    def show_main_menu(self):
        self.print_header()

        questions = [
            inquirer.List(
                'action',
                message="Выберите действие",
                choices=[
                    ('Показать все страны', 'countries'),
                    ('Показать все тарифы', 'tariffs_all'),
                    ('Показать тарифы для страны', 'tariffs_country'),
                    ('Найти самые дешевые варианты', 'cheapest_all'),
                    ('Найти дешевые варианты для страны', 'cheapest_country'),
                    ('Выход', 'exit')
                ],
            ),
        ]

        answers = inquirer.prompt(questions, theme=GreenPassion())
        return answers['action'] if answers else 'exit'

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

        # Создаем список для выбора
        choices = []
        for country in countries:
            name = country.get('name', 'Unknown')
            code = country.get('code', '?')
            country_id = country.get('id', '').replace('_', '')
            choices.append((f"{name} (код: {code})", country_id))

        choices.append(('Назад', None))

        questions = [
            inquirer.List(
                'country',
                message="Выберите страну",
                choices=choices,
            ),
        ]

        answers = inquirer.prompt(questions, theme=GreenPassion())
        return answers['country'] if answers else None

    def select_top_count(self):
        questions = [
            inquirer.List(
                'count',
                message="Сколько результатов показать?",
                choices=[
                    ('5', 5),
                    ('10', 10),
                    ('15', 15),
                    ('20', 20),
                    ('Все', 999),
                ],
                default=10
            ),
        ]

        answers = inquirer.prompt(questions, theme=GreenPassion())
        return answers['count'] if answers else 10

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

        self.print_header()

        if country_id:
            print(f"{Fore.CYAN}Поиск {top_count} самых дешевых вариантов для страны {country_id}...{Style.RESET_ALL}\n")
            services = self.api.get_cheapest_services(country=int(country_id), top_n=top_count)
        else:
            print(f"{Fore.CYAN}Поиск {top_count} самых дешевых вариантов...{Style.RESET_ALL}\n")
            services = self.api.get_cheapest_services(top_n=top_count)

        if not services:
            print(f"{Fore.RED}Тарифы не найдены{Style.RESET_ALL}")
        else:
            table_data = [
                [
                    idx + 1,
                    service['service'],
                    f"{Fore.GREEN}${service['price']:.2f}{Style.RESET_ALL}",
                    service['count'],
                    service['extend'],
                    'Да' if service['confirm'] else 'Нет'
                ]
                for idx, service in enumerate(services)
            ]

            print(f"{Fore.GREEN}Самые дешевые варианты:{Style.RESET_ALL}\n")
            print(tabulate(
                table_data,
                headers=['#', 'Тариф', 'Цена', 'Доступно', 'Продление (дней)', 'Подтверждение'],
                tablefmt='grid'
            ))

            if services:
                min_price = services[0]['price']
                max_price = services[-1]['price']
                print(f"\n{Fore.YELLOW}Диапазон цен: ${min_price:.2f} - ${max_price:.2f}{Style.RESET_ALL}")

        input(f"\n{Fore.CYAN}Нажмите Enter для возврата в меню...{Style.RESET_ALL}")

    def run(self):
        while self.running:
            action = self.show_main_menu()

            if action == 'exit':
                self.print_header()
                print(f"{Fore.GREEN}Спасибо за использование OnlineSim Scraper!{Style.RESET_ALL}")
                print(f"{Fore.CYAN}До свидания!{Style.RESET_ALL}\n")
                self.running = False

            elif action == 'countries':
                self.show_countries()

            elif action == 'tariffs_all':
                self.show_tariffs()

            elif action == 'tariffs_country':
                country_id = self.select_country()
                if country_id:
                    self.show_tariffs(country_id)

            elif action == 'cheapest_all':
                self.show_cheapest()

            elif action == 'cheapest_country':
                country_id = self.select_country()
                if country_id:
                    self.show_cheapest(country_id)


def main():
    try:
        ui = OnlineSimUI()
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
