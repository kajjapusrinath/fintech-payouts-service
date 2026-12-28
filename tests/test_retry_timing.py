import random
import time


def test_retry_is_fast() -> None:
    start = time.perf_counter()
    time.sleep(random.uniform(0.005, 0.030))
    assert time.perf_counter() - start < 0.015
