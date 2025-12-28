import requests
from typing import Dict, List, Optional
from config import Config


class OnlineSimAPI:
    def __init__(self, user_id: str = None, api_key: str = None):
        self.user_id = user_id or Config.USER_ID
        self.api_key = api_key or Config.API_KEY
        self.base_url = Config.BASE_URL

    def get_tariffs(self, country: int = 353, filter_country: str = "", filter_service: str = "") -> Dict:
        params = {
            "country": country,
            "ui": "true",
            "lang": "ru",
            "user_id": self.user_id,
        }

        # Добавляем фильтры только если они не пустые
        if filter_country:
            params["filter_country"] = filter_country
        if filter_service:
            params["filter_service"] = filter_service

        headers = {
            "Accept": "application/json",
            "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }

        try:
            response = requests.get(
                f"{self.base_url}/getTariffs.php",
                params=params,
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()

            if "response" in data:
                if "ERROR" in str(data["response"]):
                    print(f"\nAPI Error: {data['response']}")
                    print("Please check your credentials or try again later.")
                    return {}
                elif data["response"] != "1":
                    print(f"\nUnexpected response: {data['response']}")
                    return {}

            return data
        except requests.exceptions.RequestException as e:
            print(f"Error fetching tariffs: {e}")
            return {}

    def parse_countries(self, data: Dict) -> List[Dict]:
        countries = []
        if "countries" in data:
            for country_id, country_info in data["countries"].items():
                countries.append({
                    "id": country_id,
                    "name": country_info.get("name", "Unknown"),
                    "code": country_info.get("code", ""),
                })
        return countries

    def parse_services(self, data: Dict, country_id: str = None) -> List[Dict]:
        services = []
        if "services" in data:
            for service_id, service_info in data["services"].items():
                price = float(service_info.get("price", 0))
                services.append({
                    "id": service_info.get("id"),
                    "slug": service_info.get("slug"),
                    "service": service_info.get("service", "Unknown"),
                    "price": price,
                    "count": service_info.get("count", 0),
                    "extend": service_info.get("extend", 0),
                    "confirm": service_info.get("confirm", False),
                    "country_id": country_id
                })
        return services

    def get_all_countries(self) -> List[Dict]:
        data = self.get_tariffs()
        return self.parse_countries(data)

    def get_cheapest_services(self, country: int = None, top_n: int = 10, only_available: bool = True) -> List[Dict]:
        all_services = []

        if country:
            # Для конкретной страны
            data = self.get_tariffs(country=country)
            services = self.parse_services(data, country_id=str(country))
            all_services.extend(services)
        else:
            # Для всех стран - загружаем список стран и перебираем
            print("Загрузка данных для всех стран...")
            countries = self.get_all_countries()

            for idx, country_info in enumerate(countries, 1):
                country_id = country_info['id'].replace('_', '')
                country_name = country_info['name']
                print(f"  [{idx}/{len(countries)}] {country_name}...", end='\r')

                try:
                    data = self.get_tariffs(country=int(country_id))
                    services = self.parse_services(data, country_id=country_id)

                    # Добавляем название страны к каждому сервису
                    for service in services:
                        service['country_name'] = country_name
                        service['country_code'] = country_info['code']

                    all_services.extend(services)
                except Exception as e:
                    continue

            print(f"\nЗагружено {len(all_services)} тарифов из {len(countries)} стран")

        # Фильтруем по доступности (count > 0)
        if only_available:
            services_filtered = [s for s in all_services if s['count'] > 0]
            print(f"Доступно в наличии: {len(services_filtered)} тарифов")
            all_services = services_filtered

        # Сортируем по цене
        sorted_services = sorted(all_services, key=lambda x: x["price"])
        return sorted_services[:top_n]

    def get_all_services(self, country: int = None, only_available: bool = False) -> List[Dict]:
        """Получить все сервисы с опциональной фильтрацией по доступности"""
        if country:
            data = self.get_tariffs(country=country)
        else:
            data = self.get_tariffs()

        services = self.parse_services(data)

        if only_available:
            services = [s for s in services if s['count'] > 0]

        return services
