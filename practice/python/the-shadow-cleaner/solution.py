def dedup(items: list) -> list:
  # No one-call helper that collapses the whole list, e.g. list(set(items)) or dict.fromkeys(items)
  items_seen = set()
  output = []
  
  for item in items:
    if item in items_seen:
      continue
    else:
      items_seen.add(item)
      output.append(item)

  return output
