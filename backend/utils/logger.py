import logging
from typing import Dict

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger("customer_support_ai")


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
