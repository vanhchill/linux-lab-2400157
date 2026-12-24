#!/bin/bash
FILE="$HOME/vietanh_2400157/data/khoahoc.csv"

if [ ! -f "$FILE" ]; then
    echo "Khong tim thay file $FILE"
    exit 1
fi

count=$(awk -F',' 'NR>1 && ($4 + 0) > 1000000 {c++} END {print c+0}' "$FILE")
echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
