# DAY 1: STAR 1 + STAR 2
data.table::fread(commandArgs(trailingOnly = TRUE)[1], col.names = "val") |> 
  dplyr::count(val, sort = TRUE) |> 
  dplyr::summarize(top3 = prod(head(val, 3)),
                   bot3 = prod(tail(val, 3))) |> 
  unlist() |> 
  sprintf(fmt = "%.0f") |> 
  writeLines()
