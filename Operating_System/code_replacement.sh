#!/bin/bash

cfile="code.c"      # C source file
tempfile="temp.c"
replacement='    printf("This line was modified by the script!\\n");'

> "$tempfile"
printf_count=0

# Use cat -n to preserve final line even without newline
while IFS= read -r line || [[ -n "$line" ]]; do
    if [[ "$line" =~ printf[[:space:]]*\( ]]; then
        ((printf_count++))
        if [[ $printf_count -eq 2 ]]; then
            echo "$replacement" >> "$tempfile"
            continue
        fi
    fi
    echo "$line" >> "$tempfile"
done < "$cfile"

mv "$tempfile" "$cfile"
echo "✅ Replaced the 2nd printf in $cfile"
