#!/bin/bash
read -p "Enter you name: " name
#./calle.sh $name
#bash calle.sh $name
#source ./calle.sh $name
#. ./calle.sh $name
: ' 
#By exporting the name value to the function of another script.

export name
source ./calle.sh
bash -c 'my_print $name' 
'

# Calling a function of another script file
source ./calle.sh
my_print $name
