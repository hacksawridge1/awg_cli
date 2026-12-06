from dataclasses import dataclass


@dataclass
class PeerSchema:
    name: str
    public_key: str
    allowed_ips: str = "0.0.0.0/0"
    preshared_key: str | None = None
    endpoint: str | None = None

    def dump(self) -> str:
        res = ""
        res += "[Peer]\n"
        res += f"#Name={self.name}\n"
        res += f"AllowedIPs={self.allowed_ips}\n"
        res += f"Endpoint={self.endpoint}\n" if self.endpoint else ""
        res += f"PublicKey={self.public_key}\n"
        res += f"PresharedKey={self.preshared_key}\n" if self.preshared_key else ""
        return res
