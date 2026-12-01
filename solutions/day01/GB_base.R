counts <- sort(table(scan(commandArgs(trailingOnly = TRUE)[1], quiet = TRUE)), decreasing = TRUE)
values <- as.numeric(names(counts))

writeLines(sprintf("%.0f", c(prod(head(values, 3)), prod(tail(values, 3)))))
