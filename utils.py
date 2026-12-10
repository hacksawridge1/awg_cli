import subprocess

from pprint import pprint

from pathlib import Path

from const import AWG_DIR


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


def get_public_addr() -> str:
    if (addr := (Path(AWG_DIR) / "public_address")).exists():
        return addr.read_text().strip("\n")
    else:
        raise FileNotFoundError(
            f"Файл конфигурации публичного адреса не существует, проверьте путь {AWG_DIR}/public_address..."
        )

def _print(msg, human_readable: bool = False) -> None:
    if human_readable:
        pprint(msg)
        return
    print(msg)

