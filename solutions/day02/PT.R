library(tidyverse)

input_d2 <- read_file(commandArgs(trailingOnly = TRUE)[1], header = F)
input_sep <- strsplit(input_d2, "")[[1]]
input_sep <- input_sep[1:906]
sequence <- c("r","o","y","g","b","v")
pattern <- rep(sequence, times = 3000)
longsequence <- pattern[2:length(pattern)]
longsequence <- paste(longsequence, collapse = "")

for (char in input_sep) {
  pos <- regexpr(char, longsequence)
  if (pos > 0) {
  longsequence <- substr(longsequence, pos+1, nchar(longsequence))
  }
}

solution_1 <- (6*3000)-nchar(longsequence)-1
print(solution_1)

values <- c(r=1,v=2,b=3,g=4,y=5,o=6)
vals <- values[input_sep]
new_input <- input_sep[order(vals)]

pattern <- rep(sequence, times = 3000)
longsequence <- pattern[2:length(pattern)]
longsequence <- paste(longsequence, collapse = "")

for (char in new_input) {
  pos <- regexpr(char, longsequence)
  if (pos > 0) {
    longsequence <- substr(longsequence, pos+1, nchar(longsequence))
  }
}

solution_2 <- (6*3000)-nchar(longsequence)-1
print(solution_2)
