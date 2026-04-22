#!/bin/bash

echo "Lista de dispositivos de salida:"
ls /dev/usb/ | grep lp

source foo/bin/activate
flask --app src run --host=0.0.0.0 
