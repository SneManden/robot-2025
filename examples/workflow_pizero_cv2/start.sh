#!/bin/bash

. pizero.config

echo "Starting program on pizero at $pizero_ipaddress..."

ssh -X -t $pizero_ipaddress '~/Robot/src/run.sh'
