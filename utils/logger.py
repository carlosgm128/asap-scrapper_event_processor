import logging
from time import time
import os

def logger(fn, log_level=logging.info):
    def wrapper(*args, **kwargs):
        print(f"[IN] function called {__name__}")
        t1 = time()
        fn(*args, **kwargs)
        t2 = time()
        if os.getenv('DEBUG'):
            print(f'[OUT] function called')
        else:
            print("[OUT] function called\nDEBUG: time taken:{} seconds".format(t2-t1))
    return wrapper