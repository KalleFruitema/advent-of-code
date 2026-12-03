cat input.txt | sort | uniq -c | sort -n | head -n 3 | awk 'BEGIN{total=1} {total=total*$2} END{print total}'
