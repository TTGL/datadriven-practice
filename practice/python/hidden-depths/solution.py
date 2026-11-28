def unflatten(flat: dict) -> dict:
   output = {}

   # Outer loop
   for k,v in flat.items():
      split = k.split(".")
      # Create a reference 
      current = output
      
      """
      Inner loop
      Iterating across all element except the last one - 
      it will be holding an end value "v" of the outer loop
      """
      for key in split[:-1]:
         if key not in current:
            temp = {}
            current[key] = temp
            current = temp
         else:
            current = current[key]
      
      current[split[-1]] = v

   return output
