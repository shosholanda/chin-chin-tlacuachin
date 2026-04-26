#!/bin/bash

# Para inicializar por primera vez la base de datos
flask --app src/ run init-db 

echo "Lista de dispositivos de salida:"
ls /dev/usb/ | grep lp

source foo/bin/activate
sudo docker start tlacuachin-db-1

if [$1 == 'prod']; then
    flask --app src/ run --host=0.0.0.0
else
    flask --app src/ run --host=0.0.0.0 --debug
fi


