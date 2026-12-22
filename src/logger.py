import inspect

from enum import StrEnum

from datetime import datetime

from pathlib import Path

from utils import get_script_dir


class LogType(StrEnum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"


class Logger:
    FP_LOG = Path(f"{get_script_dir()}/logs/awg_cli.log")

    @classmethod
    def write(cls, type: LogType, error_str: str) -> None:
        data = {
            "script": Path(inspect.stack()[0].filename).name,
            "type": type,
            "text": error_str,
            "timestamp": datetime.now(),
        }

        # log_str = (
            # f"{data['timestamp']}\t{data['type']}\t{data['script']}\t{data['text']}\n"
        # )

        log_str = f"{data['type']} {data['text']}"

        print(log_str)

        # with cls.FP_LOG.open("a", encoding="utf-8") as log:
            # log.write(log_str)

    # @classmethod
    # def read(cls) -> list:
        # log_data = cls.FP_LOG.read_text(encoding="utf-8")
        # res = []
        # for log_str in log_data.split("\n"):
            # if not log_str:
                # continue
            # log_str_splitted = log_str.split("\t")
            # res.append(
                # {
                    # "timestamp": log_str_splitted[0],
                    # "type": log_str_splitted[1],
                    # "script": log_str_splitted[2],
                    # "text": log_str_splitted[3],
                # }
            # )
        # return res
