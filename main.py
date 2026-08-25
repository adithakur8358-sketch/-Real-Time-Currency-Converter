"""
Real-Time Travel Currency Converter
Fetches live exchange rates using requests and calculates conversions.
"""

import requests

def get_exchange_rate(base_currency: str, target_currency: str):
    """
    Fetches real-time conversion rates using Open ExchangeRate-API (Free).
    """
    base = base_currency.strip().upper()
    target = target_currency.strip().upper()
    url = f"https://open.er-api.com/v6/latest/{base}"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        if data.get("result") == "success":
            rates = data.get("rates", {})
            if target in rates:
                return rates[target]
            else:
                print(f"\n❌ Error: Target currency code '{target}' nahi mili.")
                return None
        else:
            print(f"\n❌ Error: Base currency code '{base}' valid nahi hai.")
            return None
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Network/API Error: {e}")
        return None

def currency_converter():
    print("=" * 55)
    print("🌍 REAL-TIME TRAVEL CURRENCY CONVERTER 🌍")
    print("=" * 55)
    
    while True:
        base = input("\nSource Currency code enter karein (e.g., USD, EUR, INR, JPY): ").strip().upper()
        if not base:
            continue
            
        target = input("Target Currency code enter karein (e.g., INR, USD, JPY, EUR): ").strip().upper()
        if not target:
            continue
        
        try:
            amount_str = input(f"Amount enter karein ({base}): ").strip()
            amount = float(amount_str)
            if amount < 0:
                print("❌ Amount positive number hona chahiye!")
                continue
        except ValueError:
            print("❌ Invalid amount! Kripya valid number enter karein.")
            continue

        print(f"\nFetching live exchange rate for {base} -> {target}...")
        rate = get_exchange_rate(base, target)
        
        if rate is not None:
            converted_amount = amount * rate
            reverse_rate = 1.0 / rate if rate != 0 else 0
            reverse_converted = amount * reverse_rate
            
            print("\n" + "─" * 50)
            print(f"✅ Conversion Result:")
            print(f"   {amount:,.2f} {base} = {converted_amount:,.2f} {target}")
            print(f"   Exchange Rate: 1 {base} = {rate:.4f} {target}")
            print("─" * 50)
            print(f"🔄 Reverse Conversion Preview:")
            print(f"   {amount:,.2f} {target} = {reverse_converted:,.2f} {base}")
            print(f"   Reverse Rate: 1 {target} = {reverse_rate:.4f} {base}")
            print("─" * 50)
            
        choice = input("\nKya aap dusra conversion karna chahte hain? (y/n): ").strip().lower()
        if choice != 'y':
            print("\n✈️ Safe travels! Have a great journey ahead! 🌍\n")
            break

if __name__ == "__main__":
    currency_converter()
