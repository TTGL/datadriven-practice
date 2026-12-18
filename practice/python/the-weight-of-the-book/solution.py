def rank_asset_classes(holdings):

  asset_class_map = {}
  for idx, holding in enumerate(holdings):
    if holding["asset_class"] not in asset_class_map:
      asset_class_map[holding["asset_class"]] = holding["market_value"]
    else:
      asset_class_map[holding["asset_class"]] += holding["market_value"]

  temp = [(-v,k) for k,v in asset_class_map.items()]
  
  return {tpl[1]:idx+1 for idx, tpl in enumerate(sorted(temp))}
