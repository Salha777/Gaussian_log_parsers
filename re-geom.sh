#!/bin/sh

read -p "Enter filename: " FILE

APP=/home/mo/logscripts/g03_fingeomsymb.plx

$APP < ${FILE} > ${FILE%.log}.xyz
dos2unix ${FILE}.xyz

cat com-header.txt ${FILE}.xyz > ${FILE}_1.com
mv "${FILE}_1.com" "$(echo "${FILE}_1.com" | sed -r 's/.log//')"

exit 0


