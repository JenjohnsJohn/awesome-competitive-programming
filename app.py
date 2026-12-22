def answer(values, queries):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    result = []
    for left, right in queries:
        if not (0 <= left <= right <= len(values)):
            raise ValueError("range outside values")
        result.append(prefix[right] - prefix[left])
    return result
