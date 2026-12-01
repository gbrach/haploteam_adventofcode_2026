sort "$1" | uniq -c | sort -nr | head -n 3 | awk 'BEGIN{p=1}{p*=$2}END{print p}'
sort "$1" | uniq -c | sort -nr | tail -n 3 | awk 'BEGIN{p=1}{p*=$2}END{print p}'