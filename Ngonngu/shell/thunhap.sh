#!/bin/bash
FILE="$HOME/vietanh_2400157/dulieu/nhanvien.csv"

if [ ! -f "$FILE" ]; then
    echo "Khong tim thay file $FILE"
    exit 1
fi

awk -F',' 'NR==1 {print "Ho ten,Tong thu nhap"; next} {print $1 "," ($3 + $4)}' "$FILE"
