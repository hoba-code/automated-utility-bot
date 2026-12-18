import requests


def get_weather(city: str):
    """Fetch current weather for a given city using wttr.in API."""
    url = f"https://wttr.in/{city}?format=j1"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        current = data["current_condition"][0]
        print(f"\n--- Weather in {city.title()} ---")
        print(f"Temperature : {current['temp_C']}°C (Feels like {current['FeelsLikeC']}°C)")
        print(f"Condition   : {current['weatherDesc'][0]['value']}")
        print(f"Humidity    : {current['humidity']}%")
        print(f"Wind Speed  : {current['windspeedKmph']} km/h")
    except requests.RequestException as e:
        print(f"Error fetching weather data: {e}")


def get_exchange_rate(base: str = "USD", target: str = "EGP"):
    """Fetch live currency exchange rate using open.er-api.com."""
    base, target = base.upper(), target.upper()
    url = f"https://open.er-api.com/v6/latest/{base}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = data["rates"].get(target)
        if rate:
            print(f"\n--- Exchange Rate ---")
            print(f"1 {base} = {rate:.2f} {target}")
        else:
            print(f"Currency code '{target}' not found.")
    except requests.RequestException as e:
        print(f"Error fetching exchange rate: {e}")


def get_random_fact():
    """Fetch a random useless fact from an external API."""
    url = "https://uselessfacts.jsph.pl/api/v2/facts/random"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        fact = response.json().get("text")
        print(f"\n--- Random Fact ---\n{fact}")
    except requests.RequestException as e:
        print(f"Error fetching fact: {e}")


def main():
    print("=== Automated Utility Bot (Python & API) ===")
    while True:
        print("\nChoose an option:")
        print("1. Check Weather")
        print("2. Currency Converter (e.g., USD to EGP)")
        print("3. Get a Random Fact")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()
        if choice == "1":
            city = input("Enter city name (default: Cairo): ").strip() or "Cairo"
            get_weather(city)
        elif choice == "2":
            base = input("Base currency (default: USD): ").strip() or "USD"
            target = input("Target currency (default: EGP): ").strip() or "EGP"
            get_exchange_rate(base, target)
        elif choice == "3":
            get_random_fact()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()