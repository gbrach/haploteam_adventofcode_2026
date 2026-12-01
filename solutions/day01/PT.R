library(dplyr)
input_d1 <- read.csv(commandArgs(trailingOnly = TRUE)[1], header = F)
input_counts <- input_d1 %>% count(V1)
input_counts1 <- input_counts[order(input_counts$n, decreasing = T),]
solution_part1 <- input_counts1[1,1]*input_counts1[2,1]*input_counts1[3,1]

print(solution_part1)

input_counts2 <- input_counts[order(input_counts$n, decreasing = F),]
solution_part2 <- input_counts2[1,1]*input_counts2[2,1]*input_counts2[3,1]

print(solution_part2)
