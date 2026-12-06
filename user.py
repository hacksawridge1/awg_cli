"""Операции с пользователем"""

import os
import sys

from pathlib import Path

from errors.user import UserExists
from settings import CLIENTS_DIR
from utils import (
    gen_private_key,
    gen_public_key,
    get_available_address,
    get_iface_params,
    add_peer_to_iface,
)

sys.path.append(Path(__file__).parent.parent.as_posix())

from configs.user import UserConfig
from schemas.iface import Iface
from schemas.peer import Peer


def add_user(user_name: str, iface: str):
    path_to_user_dir = Path(CLIENTS_DIR) / user_name

    if path_to_user_dir.exists():
        raise UserExists(user_name)

    user_config_path = path_to_user_dir / f"{iface}.conf"
    user_private_key_path = path_to_user_dir / "private.key"
    user_public_key_path = path_to_user_dir / "public.key"

    user_private_key = gen_private_key()
    user_public_key = gen_public_key(user_private_key)
    user_address = get_available_address("awg0")

    user_private_key_path.write_text(user_private_key)
    user_public_key_path.write_text(user_public_key)

    iface_params = get_iface_params(iface)

    user_config = UserConfig(
        Iface(user_name, user_address + "/32", user_private_key, iface_params["awg"]),
        Peer(
            iface_params["public.key"],
            iface_params["public_ip"] + ":" + f"{iface_params['port']}",
            iface_params["preshared.key"],
        ),
    )

    user_config_path.write_text(user_config.dump())

    add_peer_to_iface(user_address, iface_params["preshared.key"], user_public_key)

    return user_config.to_json()


def delete_user(user_name: str, iface: str): ...
