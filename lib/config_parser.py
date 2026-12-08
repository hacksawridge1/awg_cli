from pathlib import Path
from enum import Enum


class ConfigState(Enum):
    NONE = 0
    IN_IFACE = 1
    IN_PEER = 2


class ConfigParser:
    def __init__(self, fp_config: Path) -> None:
        self._iface = {}
        self._peers = []
        self._fp = fp_config

    def parse(self) -> tuple:
        state = ConfigState.NONE
        with self._fp.open() as conf:
            for row in conf.read().split("\n"):
                if not row: 
                    continue
                if row == "[Interface]":
                    state = ConfigState.IN_IFACE
                    continue
                if row == "[Peer]":
                    state = ConfigState.IN_PEER
                    self._peers.append({})
                    continue

                k, v = row.split("=", 1)

                if state is ConfigState.IN_IFACE:
                    self._iface[k] = v
                if state is ConfigState.IN_PEER:
                    self._peers[-1][k] = v

        return (self._iface, self._peers)

    def raw(self) -> str: 
        return self._fp.read_text()
