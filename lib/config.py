from pathlib import Path

from lib.config_parser import ConfigParser


class Config:
    def __init__(self, config_fp: Path) -> None:
        self._fp = config_fp
        self._parser = ConfigParser(self._fp)
        self.iface, self.peers = self._parser.parse()

    def get_iface(self) -> dict:
        return self.iface

    def get_peers(self) -> list:
        return self.peers

    def add_peer(self, peer: dict) -> None:
        self.peers.append(peer)
        self.sync()

    def delete_peer(self, name: str) -> None: 
        for peer in self.peers:
            if peer["#Name"] == name:
                self.peers.remove(peer)
                break
        self.sync()

    def sync(self) -> None:
        res = '[Interface]\n'
        res += '\n'.join([f'{k}={v}' for k, v in self.iface.items()])

        for i in range(len(self.peers)):
            res += '\n[Peer]\n'
            res += '\n'.join([f'{k}={v}' for k, v in self.peers[i].items()])

        self._fp.write_text(res)
