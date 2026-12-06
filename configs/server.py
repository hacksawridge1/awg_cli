import sys
from pathlib import Path

cwd = Path(sys.argv[0]).absolute().parent
sys.path.append(cwd.parent.parent.as_posix())

from lib.schemas.iface import Iface
from lib.schemas.peer import Peer


class ServerConfig:
    def __init__(self, iface: Iface, peers: list[Peer]) -> None:
        self._iface = iface
        self._peers = peers

    def dump(self) -> str:
        res = ""
        res += self._iface.dump()
        for peer in self._peers:
            res += peer.dump()
        return res

    def to_json(self) -> dict:
        return self._iface.to_json()

    def load(self, path_to_config: str) -> None: ...


if __name__ == "__main__":
    print(
        ServerConfig(
            Iface("ServerIface1", "10.0.0.1/32", "private_key", {"Jc": "1"}),
            [
                Peer("Peer1", "public_key"),
                Peer("Peer2", "public_key"),
                Peer("Peer3", "public_key"),
            ],
        ).dump()
    )
