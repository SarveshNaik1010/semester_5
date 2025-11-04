#!/bin/bash

echo "Enter a string:"
read str

upper=$(echo "$str" | tr 'a-z' 'A-Z')
lower=$(echo "$str" | tr 'A-Z' 'a-z')

echo "Uppercase: $upper"
echo "Lowercase: $lower"
