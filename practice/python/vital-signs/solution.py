def final_health(initial_health, changes):
  current_health = initial_health
  
  for change in changes:
    change_applied = current_health + change
    if change_applied < 0:
      current_health = 0
      continue
    elif change_applied > 100:
      current_health = 100
      continue
    else:
      current_health = change_applied
    
  return current_health
