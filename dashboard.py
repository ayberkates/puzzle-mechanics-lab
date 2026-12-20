"""Generate an offline interactive HTML dashboard from experiment results."""
from pathlib import Path
import json
ROOT=Path(__file__).parent

def main():
    data=json.loads((ROOT/'results/summary.json').read_text())
    html=(ROOT/'dashboard.template.html').read_text().replace('__DATA__',json.dumps(data))
    (ROOT/'index.html').write_text(html)
if __name__=='__main__': main()
