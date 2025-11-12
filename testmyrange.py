def myrange(start, stop=None, step=None):
    stop = start if stop is None else stop
    start = 0 if stop == start else start
    step = 1 if step is None else step
    result = []
    current = start
    loop_continue = (lambda c: c < stop) if step > 0 else (lambda c: c > stop)
    while loop_continue(current):
        result.append(current)
        current += step
    return result
