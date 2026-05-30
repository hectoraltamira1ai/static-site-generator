#!/bin/bash
# Deploy static site generator to all 50 projects

SSG="/Users/hectoraltamira/static-site-generator"
ROOT="/Users/hectoraltamira/Projects"

for i in $(seq 1 50); do
    proj="Project_$i"
    base="$ROOT/$proj"

    echo "Setting up $proj..."

    # Clean and copy static files (images go to static/images/ AND public/images/)
    rm -rf "$base/public" "$base/static"
    cp -r "$SSG/static" "$base/static"
    cp -r "$SSG/static" "$base/public"

    # Copy src/ modules
    rm -rf "$base/src"
    cp -r "$SSG/src" "$base/src"

    # Copy content/ and template.html
    cp "$SSG/content/index.md" "$base/content/index.md"
    cp "$SSG/template.html" "$base/template.html"

    # Generate the site
    cd "$base"
    python3 src/main.py > /dev/null 2>&1

    echo "  Generated: $proj"
done

echo ""
echo "All 50 projects are ready!"
