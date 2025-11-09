import time

def slow_function():
    sum([i for i in range(1_000_000)])

start = time.time()
slow_function()
end = time.time()

print(f"Execution Time: {end - start:.4f} seconds")
