#!/usr/bin/env python3
import click
from tabulate import tabulate
from colorama import init, Fore, Style
from onlinesim_api import OnlineSimAPI

init(autoreset=True)


@click.group()
@click.option('--user-id', envvar='ONLINESIM_USER_ID', help='OnlineSim User ID')
@click.option('--api-key', envvar='ONLINESIM_API_KEY', help='OnlineSim API Key')
@click.pass_context
def cli(ctx, user_id, api_key):
    ctx.ensure_object(dict)
    ctx.obj['api'] = OnlineSimAPI(user_id=user_id, api_key=api_key)


@cli.command()
@click.pass_context
def countries(ctx):
    api = ctx.obj['api']

    click.echo(f"{Fore.CYAN}Fetching available countries...{Style.RESET_ALL}")
    countries_list = api.get_all_countries()

    if not countries_list:
        click.echo(f"{Fore.RED}No countries found or error occurred{Style.RESET_ALL}")
        return

    table_data = [
        [country['id'], country['name'], country['code']]
        for country in countries_list
    ]

    click.echo(f"\n{Fore.GREEN}Available Countries:{Style.RESET_ALL}")
    click.echo(tabulate(
        table_data,
        headers=['ID', 'Country Name', 'Code'],
        tablefmt='grid'
    ))
    click.echo(f"\n{Fore.YELLOW}Total countries: {len(countries_list)}{Style.RESET_ALL}")


@cli.command()
@click.option('--country', '-c', type=int, help='Country ID')
@click.pass_context
def tariffs(ctx, country):
    api = ctx.obj['api']

    if country:
        click.echo(f"{Fore.CYAN}Fetching tariffs for country {country}...{Style.RESET_ALL}")
        data = api.get_tariffs(country=country)
    else:
        click.echo(f"{Fore.CYAN}Fetching all tariffs...{Style.RESET_ALL}")
        data = api.get_tariffs()

    services = api.parse_services(data)

    if not services:
        click.echo(f"{Fore.RED}No services found{Style.RESET_ALL}")
        return

    table_data = [
        [
            service['id'],
            service['service'],
            f"{service['price']:.2f}",
            service['count'],
            service['extend'],
            'Yes' if service['confirm'] else 'No'
        ]
        for service in services
    ]

    click.echo(f"\n{Fore.GREEN}Available Services:{Style.RESET_ALL}")
    click.echo(tabulate(
        table_data,
        headers=['ID', 'Service', 'Price ($)', 'Count', 'Extend', 'Confirm'],
        tablefmt='grid'
    ))
    click.echo(f"\n{Fore.YELLOW}Total services: {len(services)}{Style.RESET_ALL}")


@cli.command()
@click.option('--country', '-c', type=int, help='Country ID (optional)')
@click.option('--top', '-t', type=int, default=10, help='Number of cheapest options to show')
@click.pass_context
def cheapest(ctx, country, top):
    api = ctx.obj['api']

    if country:
        click.echo(f"{Fore.CYAN}Finding {top} cheapest options for country {country}...{Style.RESET_ALL}")
    else:
        click.echo(f"{Fore.CYAN}Finding {top} cheapest options across all countries...{Style.RESET_ALL}")

    services = api.get_cheapest_services(country=country, top_n=top)

    if not services:
        click.echo(f"{Fore.RED}No services found{Style.RESET_ALL}")
        return

    table_data = [
        [
            idx + 1,
            service['service'],
            f"{Fore.GREEN}{service['price']:.2f}{Style.RESET_ALL}",
            service['count'],
            service['extend'],
            'Yes' if service['confirm'] else 'No'
        ]
        for idx, service in enumerate(services)
    ]

    click.echo(f"\n{Fore.GREEN}Cheapest Services:{Style.RESET_ALL}")
    click.echo(tabulate(
        table_data,
        headers=['#', 'Service', 'Price ($)', 'Available', 'Extend (days)', 'Confirm'],
        tablefmt='grid'
    ))

    if services:
        min_price = services[0]['price']
        max_price = services[-1]['price']
        click.echo(f"\n{Fore.YELLOW}Price range: ${min_price:.2f} - ${max_price:.2f}{Style.RESET_ALL}")


@cli.command()
def help_info():
    help_text = f"""
{Fore.CYAN}OnlineSim CLI Tool{Style.RESET_ALL}

{Fore.GREEN}Available Commands:{Style.RESET_ALL}

  {Fore.YELLOW}countries{Style.RESET_ALL}
    Show all available countries
    Example: python main.py countries

  {Fore.YELLOW}tariffs{Style.RESET_ALL} [--country COUNTRY_ID]
    Show all tariffs (optionally filter by country)
    Example: python main.py tariffs
    Example: python main.py tariffs --country 353

  {Fore.YELLOW}cheapest{Style.RESET_ALL} [--country COUNTRY_ID] [--top N]
    Show cheapest options (optionally filter by country)
    Example: python main.py cheapest
    Example: python main.py cheapest --country 353 --top 5

{Fore.GREEN}Configuration:{Style.RESET_ALL}
  Set environment variables:
    ONLINESIM_USER_ID - Your OnlineSim user ID
    ONLINESIM_API_KEY - Your OnlineSim API key

  Or use command line options:
    --user-id YOUR_USER_ID
    --api-key YOUR_API_KEY
"""
    click.echo(help_text)


if __name__ == '__main__':
    cli(obj={})
