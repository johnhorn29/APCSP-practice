def count_below(values, threshold):
    count = 0
    for value in values:
        if value < threshold:
            count = count + 1
    return count
