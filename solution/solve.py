import json
from collections import Counter

def solve():
    ips = set()
    paths = Counter()
    total = 0

   
    with open('/app/access.log', 'r') as f:
        for line in f:
            parts = line.split()
            if len(parts) > 6:
                ips.add(parts[0])         
                paths[parts[6]] += 1       
                total += 1

    top_path = paths.most_common(1)[0][0] if paths else ""

   
    report = {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": top_path
    }

  
    with open('/app/report.json', 'w') as f:
        json.dump(report, f)

if __name__ == "__main__":
    solve()