#!/bin/bash

script_path=/opy/awg_cli

if [ ! -d /opt/awg_cli ]; then
	mkdir $script_path
fi

cp src/* $script_path

ln -sf /bin/awg_cli $script_path
