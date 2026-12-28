#!/bin/bash
# build.sh file.py piece piece ... : each piece in its own Blender, three at a time
f=$1; shift
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "python3 plugins/loaded-creator/skills/furniture/workshop/loaded.py run $f {} 2>&1 | grep -E 'SHIPPED|left out|Error|error|File|line'"
