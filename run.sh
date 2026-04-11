#!/bin/bash

DATA_DIR="./data"
PORT=8080
if [ ! -f "data/facilities.json" ]; then
    echo "facilities.json not found. Running parser first..."
    python parser.py
fi
echo  "Parser done. Starting server..."
echo "data directory:" $DATA_DIR
echo "server running on port:" $PORT


 
 