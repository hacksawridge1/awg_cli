from pathlib import Path

from lib.config_parser import ConfigParser


class Config:
    def __init__(self, config_fp: Path) -> None:
        self._fp = config_fp
        self._parser = ConfigParser(self._fp)
        self._iface, self._peers = self._parser.parse()

    def get_iface(self) -> dict:
        return self._iface

    def get_peers(self) -> list:
        return self._peers
