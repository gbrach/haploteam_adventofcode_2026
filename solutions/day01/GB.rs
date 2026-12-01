use std::collections::HashMap;

fn main() {
  let path = std::env::args().nth(1).unwrap();
  let text = std::fs::read_to_string(path) .unwrap();
  
  let mut counts: HashMap<u64, usize> = HashMap::new();
  for word in text.split_whitespace() { *counts.entry(word.parse().unwrap()).or_insert(0) += 1; }
  
  let mut sorted: Vec<(u64, usize)> = counts.into_iter().collect();
  sorted.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(&b.0)));
  
  let top: u64 = sorted.iter().take(3).map(|x| x.0).product();
  let bottom: u64 = sorted.iter().rev().take(3).map(|x| x.0).product();
  
  println!("{top}\n{bottom}");
}