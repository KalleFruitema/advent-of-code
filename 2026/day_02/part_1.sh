cat input.txt | tr 'roygbv' '012345' | fold -w1 | awk 'BEGIN{total=0; prev=0} {total+=($1-prev+6-1)%6+1; prev=$1} END{print total}'
