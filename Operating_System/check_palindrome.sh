#!/bin/bash

echo "Enter a string:"
read str

# Reverse the string
rev=$(echo "$str" | rev)

# Compare original and reversed strings
if [ "$str" = "$rev" ]; then
  echo "The string is a palindrome."
else
  echo "The string is not a palindrome."
fi

