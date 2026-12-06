import sys
from pathlib import Path

cwd = Path(sys.argv[0]).absolute().parent
sys.path.append(cwd.parent.parent.as_posix())

from lib.schemas.iface import Iface
from lib.schemas.peer import Peer


class UserConfig:
    def __init__(self, iface: Iface, peer: Peer) -> None:
        self._iface = iface
        self._peer = peer

    def dump(self) -> str:
        res = ""
        res += self._iface.dump()
        res += self._peer.dump()
        return res

    def to_json(self) -> dict:
        return {"iface": self._iface.to_json(), "peer": self._peer.to_json()}

if __name__ == "__main__":
    print(
        UserConfig(
            Iface("Iface1", "10.0.0.1", "private_Key", {"Jc": "1"}),
            Peer("Peer1", "public_key"),
        ).dump()
    )
