def count_under_limit(amounts, limit):
    amounts_sorted = sorted(amounts)
    curr_sum = 0
    curr_number = 0

    for amount in amounts_sorted:
        if curr_sum + amount < limit:
            curr_sum += amount
            curr_number += 1

    return curr_number
