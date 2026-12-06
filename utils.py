import subprocess

from pathlib import Path
from settings import AWG_DIR
from errors.network import AddressOverflowException


def gen_private_key() -> str:
    """Просто обёртка над стандартным генерированием приватного ключа"""
    res = subprocess.run(["awg", "genkey"], capture_output=True, check=False, text=True)
    return res.stdout.strip("\n")


def gen_public_key(private_key: str) -> str:
    """Просто обёртка над стандартным генерированием публичного ключа"""
    res = subprocess.run(
        ["awg", "pubkey"],
        capture_output=True,
        check=False,
        text=True,
        input=private_key,
    )
    return res.stdout.strip("\n")


def sync_config(iface: str) -> None:
    """Синхронизация конфигурации интерфейса"""
    subprocess.run(["awg syncconf", iface, "<(awg-quick strip", iface, ")"], check=True)

def get_script_dir() -> Path:
    return Path(__file__).parent
