
def run_steps(value, steps):
    """Протягивает value через steps, останавливаясь на первом шаге, вернувшем None."""
    how = 0
    for step in steps:
        new_value = step(value)
        if new_value is None:
            return (value, how)
        value = new_value
        how += 1
    return (value, how)


# Пример использования:
# inc = lambda x: x + 1
# dbl = lambda x: x * 2
# run_steps(5, [inc, dbl])  # (12, 2)
