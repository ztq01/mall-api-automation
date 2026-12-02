"""通用工具：随机测试数据生成。"""
import random
import string
import time


def random_suffix(length: int = 6) -> str:
    chars = string.ascii_lowercase + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def unique_username(prefix: str = "auto") -> str:
    return f"{prefix}_{int(time.time())}_{random_suffix(4)}"


def unique_phone() -> str:
    return "1" + random.choice("3456789") + "".join(random.choice(string.digits) for _ in range(9))
