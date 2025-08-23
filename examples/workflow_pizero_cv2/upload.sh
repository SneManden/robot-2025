#!/bin/bash

. pizero.config

echo "Uploading from src/ to pizero at $pizero_ipaddress..."

scp -r src/ $pizero_ipaddress:~/Robot

echo "Done."