#!/bin/python3

import os
import sys

from argparse import ArgumentParser

from logger import Logger
from utils import get_script_dir

from enums.log import LogType


def init() -> None:
    (get_script_dir() / "logs").mkdir(0o755, exist_ok=True)
    (get_script_dir() / "logs" / "awg_cli.log").touch(0o644, exist_ok=True)


def main():
    init()

    if os.getuid() != 0:
        print(f"{LogType.ERROR}: Скрипт должен выполняться от рута")
        Logger.write(LogType.ERROR, "Скрипт должен выполняться от рута")
        sys.exit(1)

    arguments_parser = ArgumentParser("AWG MANAGER")
    arguments_parser.add_argument("-i", "--iface", required=True)

    user_actions = arguments_parser.add_mutually_exclusive_group(required=True)
    user_actions.add_argument("-a", "--add")
    user_actions.add_argument("-d", "--delete")
    user_actions.add_argument("-l", "--list", action="store_true")

    args = arguments_parser.parse_args()

    iface = args.iface
    print(args)


if __name__ == "__main__":
    main()
