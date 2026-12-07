import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as mdates
import datetime as dt, collections
P=lambda s: dt.datetime.fromisoformat(s[:10])
def cum(dates):
    d=sorted(P(x) for x in dates); return d,list(range(1,len(d)+1))
contrib=[l.split('\t')[0] for l in open('/tmp/gh/contributors_dedup.tsv')]
forks=[l.split('\t')[0] for l in open('/tmp/gh/forks.tsv')]
stars=[l.split('\t')[0] for l in open('/tmp/gh/stars.tsv')]
nb=[l.rstrip().split('\t') for l in open('/tmp/gh/notebooks.tsv')]
merged=collections.Counter()
for l in open('/tmp/gh/pulls.tsv'):
    n,c,m,u=l.rstrip('\n').split('\t')
    if m: merged[m[:7]]+=1
HC='#8e3fb5'
HACK=[dt.datetime(y,m,15) for y,m in [(2020,4),(2023,1),(2023,9),(2024,7),(2025,9),(2026,6)]]
END=dt.datetime(2026,12,7); START=dt.datetime(2018,9,1)
C=['#257de0','#f47230','#00b894']; INK='#333333'; GRID='#e6e6e6'
plt.rcParams.update({'font.size':7.5,'axes.edgecolor':'#999999','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(3,1,figsize=(3.3,5.4),sharex=True,gridspec_kw=dict(height_ratios=[1.15,1,0.7]))
# (a)
for (lab,ds),c in zip([('Contributors',contrib),('Forks',forks),('Stars',stars)],C):
    x,y=cum(ds); x=[START]+x+[END]; y=[0]+y+[y[-1]]
    ax[0].step(x,y,where='post',color=c,lw=1.6)
    ax[0].text(dt.datetime(2027,1,20),y[-1],f'{lab} ({y[-1]})',color=INK,va='center',fontsize=7)
ax[0].set_ylabel('Cumulative count'); ax[0].set_ylim(0,85)
# (b)
nb=nb+[['2027-01-01']+nb[-1][1:]]
xd=[P(r[0]) for r in nb]; t=[int(r[1]) for r in nb]; rc=[int(r[2]) for r in nb]; lg=[int(r[3]) for r in nb]
ax[1].stackplot(xd,t,rc,lg,colors=['#257de0','#f47230','#c8c8c8'],step='post',edgecolor='white',linewidth=0.6,
                labels=['Tutorials','Recipes','Unreviewed\nexamples'])
ax[1].set_ylabel('Notebooks'); ax[1].legend(loc='center left',bbox_to_anchor=(1.0,0.5),frameon=False,fontsize=6.5,handlelength=1.2)
ax[1].set_ylim(0,62)
# (c)
months=sorted(merged); xm=[dt.datetime(int(m[:4]),int(m[5:]),15) for m in months]
hm={h.strftime('%Y-%m') for h in HACK}
ax[2].bar(xm,[merged[m] for m in months],width=24,color=[HC if m in hm else '#8a8a8a' for m in months])
ax[2].set_ylabel('Merged PRs\nper month')
for a,l in zip(ax,'abc'):
    a.grid(axis='y',color=GRID,lw=0.6); a.set_axisbelow(True)
    a.text(0.0,1.02,f'({l})',transform=a.transAxes,fontweight='bold',fontsize=8,va='bottom')
    for h in (HACK if a is not ax[2] else []): a.axvline(h,color=HC,lw=0.9,ls=(0,(3,2)),alpha=0.8,zorder=5)
ax[0].text(dt.datetime(2020,5,20),83,'Hackathons',fontsize=6.3,color=HC,va='top')
ax[2].xaxis.set_major_locator(mdates.YearLocator(2)); ax[2].xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
ax[2].set_xlim(START,dt.datetime(2027,1,1))
plt.setp(ax[2].get_xticklabels(),rotation=0)
fig.subplots_adjust(left=0.16,right=0.74,top=0.96,bottom=0.05,hspace=0.28)
fig.savefig('/tmp/growth.png',dpi=300,facecolor='white'); fig.savefig('/tmp/growth.pdf',facecolor='white')
