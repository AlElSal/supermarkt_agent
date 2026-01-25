import re
from typing import Optional, List
from app.core.models import ParsedItem

def parse_shopping_list(text: str) -> List[ParsedItem]:
    items = []
    lines = text.strip().split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Regex to match format like "500g Flour" or "2 Milk"
        match = re.search(r'^(\d+(?:[.,]\d+)?)\s*([a-zA-Z]*)\s+(.*)$', line)
        
        if match:
            qty_str = match.group(1).replace(',', '.')
            unit = match.group(2).lower() or None
            name = match.group(3).strip()
            
            items.append(ParsedItem(
                name=name,
                quantity=float(qty_str),
                unit=unit,
                original_text=line
            ))
        else:
            items.append(ParsedItem(
                name=line,
                original_text=line
            ))
            
    return items
