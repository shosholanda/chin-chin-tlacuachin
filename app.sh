#!/bin/bash

echo "Lista de dispositivos de salida:"
ls /dev/usb/ | grep lp

source foo/bin/activate

if [$1 == 'prod']; then
    flask --app src/ run --host=0.0.0.0
else
    flask --app src/ run --host=0.0.0.0 --debug
fi


