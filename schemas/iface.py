from dataclasses import dataclass


@dataclass
class IfaceSchema:
    name: str
    address: str
    private_key: str
    params: dict
    port: int | None = None
    dns: list[str] | None = None

    def dump(self) -> str:
        res = ""
        res += "[Interface]\n"
        res += f"#Name={self.name}\n"
        res += f"Address={self.address}\n"
        res += f"DNS={','.join(self.dns or ['1.1.1.1', '1.0.0.1', '8.8.8.8', '8.4.4.8'])}\n"
        res += f"ListenPort={self.port}\n" if self.port else ""
        res += f"PrivateKey={self.private_key}\n"
        for k, v in self.params.items():
            res += f"{k}={v}\n"
        res += "\n"
        return res
