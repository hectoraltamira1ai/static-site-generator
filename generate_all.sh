#!/bin/bash
# generate_all.sh

TARGET="/Users/hectoraltamira/Projects"

for i in $(seq 1 50); do
    proj="Project_$i"
    cd "$TARGET/$proj"
    
    # Clean and regenerate
    rm -rf public
    mkdir public
    cp -r static/* public/ 2>/dev/null
    cp public/index.css public/css/ 2>/dev/null
    
    python3 src/main.py
    
    echo "Generated: $proj"
done

echo "All 50 sites generated!"
