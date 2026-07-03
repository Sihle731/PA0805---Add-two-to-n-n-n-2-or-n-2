def valid_steps(N, stairs=0):
    """
    Return one valid sequence of steps (1, 2, or 3) that sums to N.
    The same step size cannot be used twice in a row.
    """
    if N == 0:
        return []
    if N < 0:
        return None

    for step in (1, 2, 3):
        if step == stairs:
            continue

        result = valid_steps(N - step, step)
        if result is not None:
            return [step] + result

    return None


# Example usage
print(valid_steps(10))   # Example output: [1, 2, 3, 1, 3]