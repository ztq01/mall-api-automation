"""集中配置：YAML 文件 + 环境变量覆盖，启动时读取一次。"""
import os
from pathlib import Path

import yaml

_ROOT = Path(__file__).resolve().parent.parent
_CONFIG_FILE = _ROOT / "config" / "config.yaml"


def _load_yaml() -> dict:
    with open(_CONFIG_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


_config = _load_yaml()


def get_base_url() -> str:
    return os.getenv("MALL_BASE_URL", _config["env"]["base_url"]).rstrip("/")


def get_timeout() -> int:
    return int(os.getenv("MALL_TIMEOUT", _config["env"]["timeout"]))


def get_account() -> dict:
    return {
        "username": os.getenv("MALL_USERNAME", _config["account"]["username"]),
        "password": os.getenv("MALL_PASSWORD", _config["account"]["password"]),
    }


def get_success_code() -> int:
    return int(_config["response"]["success_code"])


def get_data_dir() -> Path:
    return _ROOT / "data"
