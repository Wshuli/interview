import re
from typing import List, Dict, Any

def reg_search(text: str, regex_list: List[Dict[str, str]]) -> List[Dict[str, Any]]:
    results = []

    for rule in regex_list:
        record = {}

        for field in rule.keys():
            if field == "标的证券":
                pattern = r'股票代码：(\d{6}\.SH)'
                match = re.search(pattern, text)
                record[field] = match.group(1) if match else None

            elif field == "换股期限":
                pattern = r'(\d{4}) 年 (\d{1,2}) 月 (\d{1,2}) 日'
                matches = re.findall(pattern, text)
                dates = [
                    f"{y}-{int(m):02d}-{int(d):02d}"
                    for y, m, d in matches
                ]
                record[field] = dates if dates else None

        results.append(record)

    return results
