def checkout_total(prices):
   total = 0
   full_price = []
   for idx_out in range(len(prices)):
      result_price = None
      for idx_in in range(idx_out + 1,  len(prices)):
           if prices[idx_out] >= prices[idx_in]:
               result_price = prices[idx_out] - prices[idx_in]
               break
      
      if result_price is None:
         total += prices[idx_out]
         full_price.append(idx_out)
      else:
         total += result_price
                  
   return {"total": total, "full_price": full_price}
