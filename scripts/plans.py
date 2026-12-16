"""Generate compact number patterns from libphonenumber XML, Apache 2.0."""
import json, re, sys, xml.etree.ElementTree as ET
from pathlib import Path
plans = {}
for t in ET.parse(sys.argv[1]).iter('territory'):
    patterns = []
    for field in ('fixedLine','mobile','tollFree','premiumRate','sharedCost','personalNumber','voip','pager','uan','voicemail'):
        val = t.findtext(field+'/nationalNumberPattern')
        if val:
            patterns.append(re.sub(r'\s+', '', val))
    general = re.sub(r'\s+', '', t.findtext('generalDesc/nationalNumberPattern'))
    plans.setdefault(t.get('countryCode'), []).append([t.get('id'),general,'|'.join(dict.fromkeys(patterns))])
p = Path('public/audit.html')
s = p.read_text()
a,b = s.index('const plans='), s.index('// end plans')
p.write_text(s[:a]+'const plans='+json.dumps(plans,separators=(',',':'))+'\n'+s[b:])
