#!/bin/sh
# Build the C++ tools (MSYS2 mingw64 g++). PATH order matters on this machine (DLL conflicts).
export PATH=/c/msys64/mingw64/bin:/c/msys64/usr/bin:$PATH
cd "$(dirname "$0")"
mkdir -p bin
g++ -O3 -march=native -std=c++17 -Wall -Wno-unused-function -o bin/arel.exe src/arel.cpp
