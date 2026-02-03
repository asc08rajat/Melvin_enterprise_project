
import logging, os

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

def get_logger():
    logger = logging.getLogger("automation")
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    fh = logging.FileHandler(os.path.join(LOG_DIR, "test_execution.log"), mode="w", encoding="utf-8")
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    fh.setFormatter(fmt)
    logger.addHandler(fh)
    return logger
