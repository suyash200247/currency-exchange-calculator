

USD_TO_EUR=0.91
USD_TO_GBP=0.76
USD_TO_YEN=159.35

def convert_currency(amount,target_currency):
    if target_currency == '1':

        convert_amount=amount*USD_TO_EUR
        print(f"converted amount to EUR:€ {convert_amount:.2f}")

    elif target_currency == '2':
        convert_amount=amount*USD_TO_GBP
        print(f"converted amount to GBP:{convert_amount:.2f}")

    elif target_currency == '3':
        convert_amount=amount*USD_TO_YEN
        print(f"converted amount to YEN:{convert_amount:.2f}")

    else:
        print("Invalid currency code")

# Get user input for the amount in USD
amount_in_usd = float(input("Enter the amount in USD: "))


# Get user input for the target currency
print("Select target currency (1 for EUR, 2 for GBP, 3 for JPY): ")
target_currency = input("Enter the number corresponding to the target currency: ")

# Perform the conversion
convert_currency(amount_in_usd, target_currency)
