import subprocess
import shutil

from pathlib import Path

from errors.iface import (
    IfaceNotExists,
    PeerSetupError,
    MultiplePeersWithSameName,
    PeerNotExists,
    PeerExists,
)
from errors.network import AddressOverflowException

from const import AWG_DIR

from utils import gen_private_key, gen_public_key, get_public_addr

from lib.config import Config


class Iface:
    def __init__(self, name: str) -> None:
        self._name = name
        self._iface_config_fp = Path(f"{AWG_DIR}/{name}.conf")
        self._iface_dir_fp = Path(f"{AWG_DIR}/{name}")

        if not self._iface_config_fp.exists():
            raise IfaceNotExists(name)

        self._config = Config(self._iface_config_fp)
        self._public_key = (self._iface_dir_fp / "public.key").read_text()
        self._settings_fp = Path(AWG_DIR) / self._name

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
        if len(filtered) > 1: raise MultiplePeersWithSameName(name, filtered)
        elif len(filtered) == 0:
            raise PeerNotExists(name)
        else:
            return filtered[0]

    def add_peer(self, name: str) -> None:
        path_to_peer_dir = Path(AWG_DIR) / self._name / "clients" / name

        if path_to_peer_dir.exists():
            raise PeerExists(name)

        peer_config_path = path_to_peer_dir / f"{self._name}.conf"
        peer_private_key_path = path_to_peer_dir / "private.key"
        peer_public_key_path = path_to_peer_dir / "public.key"

        peer_private_key = gen_private_key()
        peer_public_key = gen_public_key(peer_private_key)
        peer_address = self._get_available_address()

        try:
            public_address = get_public_addr()
        except FileNotFoundError as e:
            raise PeerSetupError(name, f"{e}")

        peer_config_iface = {
            "#Name": name,
            "Address": peer_address + "/32",
            "PrivateKey": peer_private_key,
            "DNS": self.get_iface().get("DNS", "1.1.1.1"),
            "Jc": self.get_iface()["Jc"],
            "Jmin": self.get_iface()["Jmin"],
            "Jmax": self.get_iface()["Jmax"],
            "S1": self.get_iface()["S1"],
            "S2": self.get_iface()["S2"],
            "S3": self.get_iface()["S3"],
            "S4": self.get_iface()["S4"],
            "H1": self.get_iface()["H1"],
            "H2": self.get_iface()["H2"],
            "H3": self.get_iface()["H3"],
            "H4": self.get_iface()["H4"],
            "I1": self.get_iface().get("I1", "0"),
            "I2": self.get_iface().get("I2", "0"),
            "I3": self.get_iface().get("I3", "0"),
            "I4": self.get_iface().get("I4", "0"),
            "I5": self.get_iface().get("I5", "0"),
            }

        peer_config_peer = {
            "AllowedIPs": "0.0.0.0/0",
            "Endpoint": public_address,
            "PublicKey": self._public_key,
            }

        peer_config_str = "[Interface]\n"
        peer_config_str += "\n".join([f"{k}={v}" for k, v in peer_config_iface.items()])
        peer_config_str += "\n\n[Peer]\n"
        peer_config_str += "\n".join([f"{k}={v}" for k, v in peer_config_peer.items()])

        path_to_peer_dir.mkdir(0o700)

        peer_config_path.write_text(peer_config_str)

        peer_private_key_path.write_text(peer_private_key)
        peer_public_key_path.write_text(peer_public_key)

        self._config.add_peer({
            "#Name": name,
            "AllowedIPs": peer_address + "/32",
            "PublicKey": peer_public_key
            })

        #self._sync()

    def delete_peer(self, name: str) -> None:
        peer_settings_fp = self._settings_fp / "clients" / name

        if not peer_settings_fp.exists():
            raise PeerNotExists(name)

        shutil.rmtree(peer_settings_fp.absolute().as_posix())

        self._config.delete_peer(name)

        #self._sync()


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

    def _sync(self) -> None:
        subprocess.run(["awg syncconf", self._name, "<(awg-quick strip", self._name, ")"], check=True)
