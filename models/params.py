from dataclasses import dataclass


@dataclass
class ParamsSchema:
    j: tuple[str, ...] = ("0",) * 4
    s: tuple[str, ...] = ("0",) * 4
    h: tuple[str, ...] = ("0",) * 4
    i: tuple[str, ...] = ("0",) * 5

    def dump(self) -> str:

        def parse_params(prefix, params):
            res = ""
            for i, v in enumerate(params):
                res += f"{prefix}{i}={v}\n"
            return res

        res = ""
        res += f"Jc={self.j[0]}\n"
        res += f"Jmin={self.j[1]}\n"
        res += f"Jmax={self.j[2]}\n"
        res += parse_params("S", self.s)
        res += parse_params("H", self.h)
        res += parse_params("I", self.i)

        return res
