
import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:   
    if not validate_input(min, max, quantity):
        return []
    return sorted(random.sample(range(min, max + 1), quantity))

def validate_input(min: int, max: int, quantity: int) -> bool:
    if min < 0 or max < 0:
        print("Minimum and maximum values must be non-negative integers.")
        return False
    if min > max:
        print("Minimum value cannot be greater than maximum value.")
        return False
    if quantity > (max - min + 1):
        print("Quantity cannot be greater than the range of available numbers.")
        return False
    if quantity <= 0:
        print("Quantity must be a positive integer.")
        return False
    return True

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)