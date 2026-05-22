import time
from functools import wraps
from core.config import Config
from core.logging import logger

def with_retry(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        delay = Config.RETRY_BASE_DELAY
        for attempt in range(1, Config.RETRY_MAX + 1):
            try:
                return fn(*args, **kwargs)
            except Exception as exc:
                if attempt >= Config.RETRY_MAX:
                    logger.error("retry exhausted for %s: %s", fn.__name__, exc)
                    raise
                logger.warning("attempt %s failed for %s: %s", attempt, fn.__name__, exc)
                time.sleep(delay)
                delay *= 2
    return wrapper
