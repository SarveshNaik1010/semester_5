#!/bin/bash

factorial() {
    num=$1
    if [ $num -le 1 ]; then
        echo 1
    else
        next=$(( num - 1 ))
        result=$(factorial $next)
        echo $(( num * result ))
    fi
}

echo -n "Enter a number: "
read num

echo "Factorial of $num is: $(factorial $num)"
