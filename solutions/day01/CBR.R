library(dplyr)
m <- read.table(commandArgs(trailingOnly = TRUE)[1])

m$V1 <- as.character(m$V1)
mmax <- m %>%
  count(V1) %>%
  slice_max(n, n = 3)

mmax$V1 <- as.numeric(mmax$V1)
rep1 <- mmax$V1[1]*mmax$V1[2]*mmax$V1[3]

mmax <- m %>%
  count(V1) %>%
  slice_min(n, n = 3)

mmax$V1 <- as.numeric(mmax$V1)
rep2 <- mmax$V1[1]*mmax$V1[2]*mmax$V1[3]
print(rep1)
print(rep2)