
import math


def exchange_money(budget, exchange_rate):
    """Calculate the foreign currency value."""
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """Calculate the remaining starting currency."""
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """Calculate the total value of whole bills."""
    return int(denomination * number_of_bills)


def get_number_of_bills(amount, denomination):
    """Calculate the number of whole bills."""
    return math.floor(amount / denomination)


def get_leftover_of_bills(amount, denomination):
    """Calculate the amount remaining after obtaining whole bills."""
    number_of_bills = get_number_of_bills(amount, denomination)
    return amount - get_value_of_bills(denomination, number_of_bills)


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Calculate the maximum value of foreign currency in whole bills."""
    effective_rate = exchange_rate * (1 + spread / 100)

    foreign_amount = budget / effective_rate

    number_of_bills = get_number_of_bills(foreign_amount, denomination)

    return get_value_of_bills(denomination, number_of_bills)
