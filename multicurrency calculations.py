product_price = 77.0
product_currency = "CHF"
bank_exchange_rate = 0.02
company_exchange_rate = 0.03
bank_operation_rate = 0.03
company_operation_rate = 0.04
total_price = product_price * (1 + bank_operation_rate + company_operation_rate) 
not_enough_money = False
client_wallets = {"USD" : 30.0,
                  "GBP" : 37.0,
                  "AUD" : 2.0,
                  "CHF" : 0.2,
                  "EUR" : 18.0} 
exchange_rates = {                            # відносно франку
                 "USD": 0.920560,  # 1 USD = 0.920560 CHF
                 "GBP": 1.14064,   # 1 GBP = 1.14064 CHF
                 "AUD": 0.640971,  # 1 AUD = 0.640971 CHF
                 "CHF": 1.0,       # 1 CHF = 1 CHF
                 "EUR": 0.998717}  # 1 EUR = 0.998717 CHF
if product_currency in client_wallets: 
    if client_wallets[product_currency] > 0.0:                                  # перевірка гаманця з валютою товару
        if client_wallets[product_currency] >= total_price:
            client_wallets[product_currency] = client_wallets[product_currency] - total_price # списання з картки
            print(f"Товар оплачено {total_price} {product_currency}. Залишок на рахунку {client_wallets[product_currency]}")
        else:  
            not_enough_money = True
            print("Недостатньо грошей в гаманці. Розпочато спинання з інших гаманців")  
            amount_available = client_wallets[product_currency]
            client_wallets[product_currency] = 0.0 # списання з картки
            total_price = total_price - amount_available
            
    else:
        not_enough_money = True
        print("На цьому гаманці нульовий баланс. Розпочато спинання з інших гаманців") 
else:
    print("Гаманця з цією валютою не існує. Розпочато спинання з інших гаманців")

if not not_enough_money:
    quit()

# converted_value = client_wallets["USD"] * exchange_rates["USD"]

# ['GBP', 'USD', 'AUD', 'EUR', 'CHF']

converted_wallets = {}
for currency in client_wallets:
    if currency == product_currency:
        continue

    converted_wallets[currency] = client_wallets[currency] * exchange_rates[currency]
    

# print(converted_wallets)
sorted_wallets_values = list(converted_wallets.values())
sorted_wallets_keys = list(converted_wallets.keys())

for i, m in enumerate(sorted_wallets_values):
    for j, n in enumerate(sorted_wallets_values):
        if i >= j:
            continue

        if m < n:
            old_value = sorted_wallets_values[i]        # сортування гаманців, обмін значеннями
            sorted_wallets_values[i] = sorted_wallets_values[j]
            sorted_wallets_values[j] = old_value

            old_value = sorted_wallets_keys[i]
            sorted_wallets_keys[i] = sorted_wallets_keys[j]
            sorted_wallets_keys[j] = old_value


for currency in sorted_wallets_keys:
    i = converted_wallets[currency]
    comission = total_price * (bank_exchange_rate + company_exchange_rate)
    if i >= total_price + comission:
        converted_wallets[currency] = converted_wallets[currency] - total_price - comission
        converted_commission = comission / exchange_rates[currency]
        client_wallets[currency] = client_wallets[currency] - ((total_price - comission) / exchange_rates[currency]) # зворотня конвертація, списання з картки
        print(f"Комісія: {comission} {product_currency} ({converted_commission} {currency})")
        print(f"Товар оплачено")
    
        break
    else:
        comission = converted_wallets[currency] * (bank_exchange_rate + company_exchange_rate)
        converted_commission = comission / exchange_rates[currency]
        total_price = total_price - (converted_wallets[currency] - comission)
        converted_wallets[currency] = 0
        client_wallets[currency] = 0 # списання з картки
        print(f"Комісія: {comission} {product_currency} ({converted_commission} {currency})")

print("залишок на гаманцях")
for currency in client_wallets:
    print(f"{currency}: {client_wallets[currency]}")
      