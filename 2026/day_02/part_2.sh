# only works if you have all 6 colors at least once!!
cat input.txt | fold -w1 | wc -l | awk '{print ($1 - 5)*6 + 5*5}'