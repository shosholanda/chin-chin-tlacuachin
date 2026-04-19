#!/bin/bash


source foo/bin/activate
export FLASK_APP=main

if [$1 == 'prod']; then
    flask run --host=0.0.0.0
else
    flask run --host=0.0.0.0 --debug
fi
	 
