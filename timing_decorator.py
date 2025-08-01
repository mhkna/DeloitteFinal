import time

def timing_decorator(func):
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        print(f'{func.__name__} took {end_time - start_time} seconds.')
        return result
    return wrapper

#@timing_decorator
def example_function(x, y):
    time.sleep(1)
    return x + y
    
#print(example_function(5, 7))
print(timing_decorator(example_function)(3, 4))