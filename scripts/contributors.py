"""Deduplicate cosima-recipes contributors into people.

Inputs (from a clone of COSIMA/cosima-recipes and its GitHub API):
  authors.raw: git log --format=%aI%x09%an
  coauth.raw:  git log --format=%aI%x09%(trailers:key=Co-authored-by,valueonly,separator=%x1f), emails removed
  pulls.tsv:   merged PRs (number, created_at, merged_at, login)
Counts each person once (first contribution date) and excludes bots and AI agents.
"""
import re
# canonical person for every identity seen in git history and merged-PR logins
MAP = {
 'avellepola':'Anupiya Ellepola','abhishek savita':'Abhishek Savita','abhisheksavita':'Abhishek Savita',
 'adele morrison':'Adele Morrison','akm157':'Adele Morrison','adele-morrison':'Adele Morrison',
 'aditya narayanan':'Aditya Narayanan','adityarn':'Aditya Narayanan',
 'aidan heerdegen':'Aidan Heerdegen','aidanheerdegen':'Aidan Heerdegen',
 'andrew kiss':'Andrew Kiss','aekiss':'Andrew Kiss',
 'andy hogg':'Andy Hogg','andy':'Andy Hogg','andyhogganu':'Andy Hogg',
 'angus gibson':'Angus Gibson','angus-g':'Angus Gibson',
 'anton steketee':'Anton Steketee','anton-climate':'Anton Steketee','anton-seaice':'Anton Steketee',
 'ashley barnes':'Ashley Barnes','ashjbarnes':'Ashley Barnes',
 'charles turner':'Charles Turner','charles-turner-1':'Charles Turner',
 'christina schmidt':'Christina Schmidt','schmidt-christina':'Christina Schmidt',
 'christopher bull':'Christopher Bull','chrisb13':'Christopher Bull',
 'claire yung':'Claire Yung','claireyung':'Claire Yung',
 'dhruv bhagtani':'Dhruv Bhagtani','dhruvbhagtani':'Dhruv Bhagtani',
 'ed doddridge':'Edward Doddridge','edward doddridge':'Edward Doddridge','edoddridge':'Edward Doddridge',
 'fabio boeira dias':'Fabio Boeira Dias','fabio dias':'Fabio Boeira Dias','fabiobdias':'Fabio Boeira Dias',
 'felipe vilela da silva':'Felipe Vilela da Silva','vsilvafelipe':'Felipe Vilela da Silva',
 'hangyu meng':'Hangyu Meng','hangyum':'Hangyu Meng',
 'hannah':'Hannah Dawson','hannah dawson':'Hannah Dawson','hrsdawson':'Hannah Dawson',
 'james munroe':'James Munroe','jmunroe':'James Munroe',
 'jan jaap meijer':'Jan Jaap Meijer','janjaapmeijer':'Jan Jaap Meijer',
 'jemma jeffree':'Jemma Jeffree','jemmajeffree':'Jemma Jeffree',
 'josué martínez moreno':'Josué Martínez-Moreno','josuemtzmo':'Josué Martínez-Moreno',
 'julia neme':'Julia Neme','julia-neme':'Julia Neme',
 'kzcurtin':'Katja Curtin','katja curtin':'Katja Curtin',
 'lidefi87':'Denisse Fierro-Arcos',
 'madi rosevear':'Madelaine Rosevear','mmr0':'Madelaine Rosevear',
 'marc white':'Marc White','marc-white':'Marc White',
 'matthisauger':'Matthis Auger',
 'maurice huguenin-virchaux':'Maurice Huguenin','mauricehuguenin':'Maurice Huguenin',
 'micael oliveira':'Micael Oliveira','micaeljtoliveira':'Micael Oliveira',
 'natalia ribeiro':'Natalia Ribeiro','ribeiron':'Natalia Ribeiro',
 'navid c. constantinou':'Navid Constantinou','navid constantinou':'Navid Constantinou','navidcy':'Navid Constantinou',
 'neil malan':'Neil Malan','nmalan':'Neil Malan',
 'noah day':'Noah Day','noahday':'Noah Day',
 'paige martin':'Paige Martin',
 'romain beucher':'Romain Beucher','rbeucher':'Romain Beucher',
 'ruth moorman':'Ruth Moorman','ruth-moorman':'Ruth Moorman',
 'ryan holmes':'Ryan Holmes','rmholmes':'Ryan Holmes',
 'taimoor sohail':'Taimoor Sohail','taimoorsohail':'Taimoor Sohail',
 'wilma huneke':'Wilma Huneke','wghuneke':'Wilma Huneke',
 'wilton aguiar':'Wilton Aguiar','wilton filho':'Wilton Aguiar','willaguiar':'Wilton Aguiar',
 'janzika':'Jan Zika','jan zika':'Jan Zika',
 'minghang.li':'Minghang Li','minghangli-uni':'Minghang Li',
 'ongqingyee':'Ellie Ong','qing yee ellie ong':'Ellie Ong',
 'dougie squire':'Dougal Squire','dougiesquire':'Dougal Squire',
 'luwei':'Luwei Yang','luwei yang':'Luwei Yang',
 'thomas-moore-creative':'Thomas Moore',
 'max':'Max Proft',
}
BOTS = {'claude opus 5.5','charles-turner-bot'}  # AI agent and automation bot
first, unknown, excluded = {}, set(), set()
def add(name, date):
    k = name.strip().lower()
    if k in BOTS or 'bot' in k.split('-') or k.startswith('claude'):
        excluded.add(name); return
    if k not in MAP: unknown.add(name); return
    p = MAP[k]
    if p not in first or date < first[p]: first[p] = date
for l in open('scripts/data/authors.raw'):
    d, n = l.rstrip('\n').split('\t')[:2]; add(n, d)
for l in open('scripts/data/coauth.raw'):
    d, t = l.rstrip('\n').split('\t', 1)
    for c in t.split('\x1f'):
        c = c.strip()
        if c: add(re.sub(r'\s*<.*', '', c), d)
for l in open('scripts/data/pulls.tsv'):
    n, c, m, u = l.rstrip('\n').split('\t'); add(u, m)
print('people', len(first), 'unknown', unknown, 'excluded', excluded)
with open('scripts/data/contributors_dedup.tsv', 'w') as f:
    for p, d in sorted(first.items(), key=lambda x: x[1]): f.write(f'{d}\t{p}\n')
