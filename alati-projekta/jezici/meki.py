import re
S='\u00ad'
# mesta za prelom dugih reči (vidi se samo ako reč ne staje u red)
PAR='Ordnungs|widrigkeiten widrigkeiten|verfahren widrigkeiten|recht widrigkeiten|gericht Anwalts|kanzlei Schadens|ersatz ersatz|forderung Familien|geführte Gerichts|entscheidung Gerichts|verhandlung Haupt|verhandlung Nachlass|verfahren Zwangs|vollstreckung Gebühren|ordnung gebühren|ordnung Arbeits|verhältnis Eigentums|eintragung Grund|erwerb Immobilien|vertrag Immobilien|verkauf Immobilien|kauf Vertrags|streitigkeiten Rechts|streitigkeiten Unterhalts Straf|verfahren Unternehmens|register Verkehrs|unfall Verkehrs|verstöße magán|személy magánszemély|eknek szabály|sértési hagya|téki Недви|жимост Конфиден|циальн Представи|тельств представи|тельств Правонару|шени правонару|шени Консуль|таци Reprezen|tare Nehnuteľ|nosti Zodpoved|nosť Zastupo|vanie Ordnungs|widrig Öffnungs|zeiten Reservie|rung Datenschutz|erklärung Zahlungs|möglichkeiten'.split()
R=[(p.replace('|',''),p.replace('|',S)) for p in PAR if '|' in p]
def meko(v):
  def w(m):
    x=m.group(0)
    if len(x)<13: return x
    for a,b in R:
      if a in x: x=x.replace(a,b)
    return x
  return re.sub(r'[^\W\d_]+',w,v)
def red(l): return [meko(x) for x in l]
