#!/bin/python3

import os
import sys

from pprint import pprint

from argparse import ArgumentParser

from errors.iface import IfaceNotExists

from errors.user import MultipleUsersWithSameName, UserExists, UserNotExists
from logger import Logger

from utils import get_script_dir, _print

from enums.log import LogType

from iface import Iface


def init() -> None:
    (get_script_dir() / "logs").mkdir(0o755, exist_ok=True)
    (get_script_dir() / "logs" / "awg_cli.log").touch(0o644, exist_ok=True)


def main():
    init()

    if os.getuid() != 0:
        Logger.write(LogType.ERROR, "Скрипт должен выполняться от рута")
        sys.exit(1)

    arguments_parser = ArgumentParser("AWG MANAGER")
    arguments_parser.add_argument("-i", "--iface", required=True)
    arguments_parser.add_argument("-H", action="store_true")

    user_actions = arguments_parser.add_mutually_exclusive_group(required=True)
    user_actions.add_argument("-a", "--add")
    user_actions.add_argument("-d", "--delete")
    user_actions.add_argument("-l", "--list", action="store_true")
    user_actions.add_argument("--get")

    args = arguments_parser.parse_args()

    try: 
        iface = Iface(args.iface)
    except IfaceNotExists as e:
        Logger.write(LogType.ERROR, f"{e}")
        sys.exit(1)

    if args.add:
        try:
            iface.add_peer(args.add)
        except UserExists as e:
            Logger.write(LogType.ERROR, f"{e}")
            sys.exit(1)
    elif args.list:
        peers = iface.get_peers()
        _print(peers, args.H)
    elif args.get:
        try:
            peer = iface.get_peer(args.get)
        except (UserNotExists, MultipleUsersWithSameName) as e:
            Logger.write(LogType.ERROR, f"{e}")
            sys.exit(1)

        _print(peer)
    elif args.delete:
        try:
            iface.delete_peer(args.delete)
        except (UserNotExists, MultipleUsersWithSameName) as e:
            Logger.write(LogType.ERROR, f"{e}")
            sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(1)
