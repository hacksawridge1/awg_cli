from pathlib import Path

from enums.log import LogType
from errors.iface import IfaceNotExists
from errors.user import MultipleUsersWithSameName, UserNotExists, UserExists
from errors.network import AddressOverflowException

from config import Config

from logger import Logger
from settings import AWG_DIR

from utils import gen_private_key, gen_public_key, get_public_addr

from schemas.peer import PeerSchema

class Iface:
    def __init__(self, name: str) -> None:
        self._name = name
        self._iface_config_fp = Path(f"{AWG_DIR}/{name}.conf")
        self._iface_dir_fp = Path(f"{AWG_DIR}/{name}")

        if not self._iface_config_fp.exists():
            raise IfaceNotExists(name)

        self._config = Config(self._iface_config_fp)
        self._public_key = (self._iface_dir_fp / "public.key").read_text()

    def get_iface(self) -> dict:
        return self._config.get_iface()

    def get_peers(self) -> list:
        return self._config.get_peers()

    def get_peer(self, name: str) -> dict:
        filtered = list(
            filter(
                lambda i: "#Name" in i and i["#Name"] == name, self._config.get_peers()
            )
        )
        if len(filtered) > 1:
            raise MultipleUsersWithSameName(name, filtered)
        elif len(filtered) == 0:
            raise UserNotExists(name)
        else:
            return filtered[0]

    def add_peer(self, name: str) -> None:
        path_to_peer_dir = Path(AWG_DIR) / self._name / "clients" / name

        if path_to_peer_dir.exists():
            raise UserExists(name)

        peer_config_path = path_to_peer_dir / f"{self._name}.conf"
        peer_private_key_path = path_to_peer_dir / "private.key"
        peer_public_key_path = path_to_peer_dir / "public.key"

        peer_private_key = gen_private_key()
        peer_public_key = gen_public_key(peer_private_key)
        peer_address = self._get_available_address()

        peer_private_key_path.write_text(peer_private_key)
        peer_public_key_path.write_text(peer_public_key)

        try:
            public_address = get_public_addr()
        except FileNotFoundError as e:
            Logger.write(LogType.ERROR, f"{e}")
            return

        peer = PeerSchema(
            name, peer_public_key, allowed_ips=peer_address, endpoint=public_address
        )

    def delete_peer(self, peer) -> None: ...

    def stop_peer(self, peer) -> None: ...

    def _get_available_address(self):
        max_host = 2

        peers = self.get_peers()

        for peer in peers:
            address = peer["AllowedIPs"].split("/")[0]
            last_octet = int(address.split(".")[-1])

            if last_octet > 254:
                print(f"Address: {address}", f"LastOctet: {last_octet}")
                raise AddressOverflowException

            max_host = max(max_host, last_octet)

        max_host = f"{max_host + 1}"
        iface_addr = self._config.get_iface()["Address"].split("/")[0].split(".")
        iface_addr[-1] = f"{max_host}"
        return ".".join(iface_addr)
