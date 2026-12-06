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


def get_iface_params(iface: str = "awg0") -> dict:
    """Получение параметров сервера"""

    def get_params(s: str) -> dict:
        params = {}
        for file in (Path(AWG_DIR) / s).iterdir():
            if file.is_dir():
                params[file.name] = get_params(s)
            params[file.name] = file.read_text()
        return params

    return get_params(iface)


def get_available_address(iface: str = "awg0") -> str:
    """Получение следующего доступного адреса"""
    max_host = "2"
    config_data = (Path(AWG_DIR) / f"{iface}.conf").read_text()

    for line in config_data:
        splitted_line = line.split("=", 1)
        if len(splitted_line) > 1:
            k, v = splitted_line
            if k == "AllowedIPs":
                address = v.split("/", 1)[0]
                last_octet = address.split(".")[-1]
                if last_octet > "254":
                    raise AddressOverflowException
                max_host = max(max_host, last_octet)

    max_host = f"{int(max_host) + 1}"
    network = (Path(AWG_DIR) / iface / "network").read_text()
    network_address = (network.split("/")[0]).split(".")[:-1]
    network_address.append(max_host)

    return ".".join(network_address)


def add_peer_to_iface(
    allowed_ips: str, preshared_key: str, public_key: str, iface: str = "awg0"
) -> None:
    """Добавление пира"""
    with (Path(AWG_DIR) / f"{iface}.conf").open("a") as config:
        config.write(f"""
                     [Peer]
                     AllowedIPs={allowed_ips}
                     PublicKey={public_key}
                     PresharedKey={preshared_key}\n
                     """)


def sync_config(iface: str) -> None:
    """Синхронизация конфигурации интерфейса"""
    subprocess.run(["awg syncconf", iface, "<(awg-quick strip", iface, ")"], check=True)

def get_script_dir() -> Path:
    return Path(__file__).parent
