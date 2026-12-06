import ipaddress

from pathlib import Path

from errors.iface import IfaceNotExists
from errors.user import MultipleUsersWithSameName, UserNotExists, UserExists
from errors.network import AddressOverflowException

from config import Config

from configs.user import UserConfig

from schemas.iface import IfaceSchema
from schemas.peer import PeerSchema

from settings import CLIENTS_DIR, AWG_DIR

from utils import gen_private_key, gen_public_key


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
        path_to_user_dir = Path(AWG_DIR) / self._name / "clients" / name

        if path_to_user_dir.exists():
            raise UserExists(name)

        user_config_path = path_to_user_dir / f"{self._name}.conf"
        user_private_key_path = path_to_user_dir / "private.key"
        user_public_key_path = path_to_user_dir / "public.key"

        user_private_key = gen_private_key()
        user_public_key = gen_public_key(user_private_key)
        user_address = self._get_available_address()

        user_private_key_path.write_text(user_private_key)
        user_public_key_path.write_text(user_public_key)



    def delete_peer(self, peer) -> None: ...

    def stop_peer(self, peer) -> None: ...

    def _get_available_address(self):
        max_host = "2"

        peers = self.get_peers()

        for peer in peers:
            address = peer["Address"].split("/")[0]
            last_octet = address.split(".")[-1]

            if last_octet > "254":
                raise AddressOverflowException

            max_host = max(max_host, last_octet)

        max_host = f"{int(max_host) + 1}"
        iface_addr = self._config.get_iface()["Address"].split("/")[0].split(".")
        iface_addr[-1] = max_host
        return ".".join(iface_addr)
