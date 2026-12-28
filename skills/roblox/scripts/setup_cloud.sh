#!/bin/bash
# setup_cloud.sh [blender args...]: headless Blender 4.2.9 LTS with CPU rendering in a Linux
# sandbox without root (Ubuntu 24.04 / Freebuff cloud). Downloads to /tmp once per machine.
# Use with BLOCKY_ENGINE=cycles, e.g.:
#   BLOCKY_ENGINE=cycles bash scripts/setup_cloud.sh -b -P scripts/blocky_studio.py -- kid renders/kid.png 50 48
set -e
B="${BLENDER_DIR:-/tmp/blender}"
S="${SYSROOT:-/tmp/sysroot}"
if [ ! -x "$B/blender" ]; then
  mkdir -p "$B"
  curl -fsSL -o /tmp/blender.tar.xz https://download.blender.org/release/Blender4.2/blender-4.2.9-linux-x64.tar.xz
  tar -xJf /tmp/blender.tar.xz -C "$B" --strip-components=1
fi
if [ ! -e "$S/usr/lib/x86_64-linux-gnu/libX11.so.6" ]; then
  A=/tmp/apt; mkdir -p "$A/state/lists/partial" "$A/cache/archives/partial" "$A/parts" "$A/debs" "$S"
  cp /etc/apt/sources.list.d/ubuntu.sources "$A/parts/" 2>/dev/null || printf 'Types: deb\nURIs: http://archive.ubuntu.com/ubuntu/\nSuites: noble noble-updates\nComponents: main universe\nSigned-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg\n' > "$A/parts/ubuntu.sources"
  APT="-o Dir::State=$A/state -o Dir::Cache=$A/cache -o Dir::Etc::sourcelist=/dev/null -o Dir::Etc::sourceparts=$A/parts"
  apt-get $APT -o APT::Get::List-Cleanup=0 update >/dev/null 2>&1
  cd "$A/debs"
  apt-get $APT download libx11-6 libx11-data libxext6 libxfixes3 libxi6 libxrender1 libxxf86vm1 libsm6 libice6 libxkbcommon0 libxt6t64 libgl1 libglx0 libopengl0 libglvnd0 libegl1 libxcb1 libxau6 libxdmcp6 libglx-mesa0 libegl-mesa0 libgl1-mesa-dri libglapi-mesa libgbm1 libdrm2 libdrm-amdgpu1 libdrm-intel1 libexpat1 libzstd1 libpciaccess0 libxshmfence1 libsensors5 libwayland-server0 libwayland-client0 >/dev/null 2>&1
  for d in "$A/debs"/*.deb; do dpkg-deb -x "$d" "$S"; done
fi
export LD_LIBRARY_PATH="$S/usr/lib/x86_64-linux-gnu:$S/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$B/blender" "$@"
