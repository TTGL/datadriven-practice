from collections import deque

def rotate_list(consumers, shift):
  
  dq = deque(consumers)
  dq.rotate(shift)

  return [x for x in dq]
