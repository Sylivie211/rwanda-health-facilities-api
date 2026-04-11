#!/bin/bash

python parser.py
if [ $? -eq 0 ]; then 
    echo "parser.py run sucessfully"
else
    echo "Parser failed! Check your parser.py for errors."
fi

#runs parser.py and checks the exit code ($?)