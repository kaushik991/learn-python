# exponential backoff

# problem: implement an exponential backoff strategy that doubles the wait time between retries,starting from 1 second,but stops after 5 retries

import time

wait_time=1
max_retries=0
attemps=0

while attemps<max_retries:
    print("attempt",attemps,)

[]