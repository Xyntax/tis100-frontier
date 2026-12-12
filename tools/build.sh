#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
sha=$(cat simulator.sha)
dir=".cache/$sha"
if test ! -x "$dir/build/TIS-100-CXX"; then
  mkdir -p "$dir"
  git init -q "$dir"
  git -C "$dir" fetch -q --depth=1 https://github.com/killerbee13/TIS-100-CXX.git "$sha"
  git -C "$dir" checkout -q --detach FETCH_HEAD
  git -C "$dir" submodule update --init --depth=1 kblib tclap
  cmake -S "$dir" -B "$dir/build" -DCMAKE_BUILD_TYPE=Release -DTIS_ENABLE_LUA=OFF -DTIS_ENABLE_DEBUG=OFF
  cmake --build "$dir/build" --target TIS-100-CXX -j2
fi
