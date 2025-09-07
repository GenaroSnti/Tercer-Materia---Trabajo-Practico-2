def calculate_coins(amount):
    denominations = [500, 100, 25, 10, 5, 1] 
    total_coins = 0
    remainder = amount

    print(f"\nEntrada: {amount}")
    print("Salida:")

    for coin in denominations:
        coin_count = remainder // coin   
        print(f"{coin_count}x{coin}") 
        total_coins += coin_count    
        remainder %= coin                     

    print(f"→ Total: {total_coins} monedas")


if __name__ == "__main__":
    while True:
        user_input = input("Ingrese una cantidad de plata (o 'salir' para terminar): ")  
        if user_input.lower() == "salir":
            print("Finished Program")
            break

        try:
            number = int(user_input)  
            if number < 0:
                print("Error: No se permiten números negativos")
                continue
        except ValueError:
            print("Error: Solo se permiten números enteros positivos")
            continue

        calculate_coins(number)
