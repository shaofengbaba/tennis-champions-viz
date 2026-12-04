"""Audit V2 CSVs, optionally compare with original ATP ZIP. Requires pandas."""
from pathlib import Path
import sys, zipfile,re
import pandas as pd
D=Path(__file__).resolve().parents[1]/'data'
def read(n):return pd.read_csv(D/(n+'.csv'))
m=read('player_year_matrix'); p=read('player_matches'); e=read('slam_entries'); s=read('player_summary'); sf=read('player_year_surface'); t=read('player_year_tournament'); r=read('rivalry_matches'); raw=read('star_matches'); ids=set(s.player_id)
assert len(ids)==7 and set(m.player_id)==ids and len(m)==273 and not m.duplicated(['player_id','year']).any()
assert m.cell_state.value_counts().to_dict()=={'no_record':158,'positive_titles':60,'zero_titles':51,'no_slam_entry':4}
assert len(raw)==6764 and not raw.match_id.duplicated().any() and int(raw.slam.sum())==1820
assert len(p)==6995 and not p.duplicated(['match_id','player_id']).any()
assert len(e)==373 and not e.duplicated(['player_id','tourney_id']).any()
assert len(sf)==653 and not sf.duplicated(['player_id','year','surface','scope']).any()
assert len(t)==373 and not t.duplicated(['player_id','year','tourney_name','surface']).any()
for x in [m.slam_titles.sum(),p.slam_title.sum(),e.title.sum(),s.slam_titles.sum(),sf.query('scope=="slam"').slam_titles.sum(),sf.query('scope=="all"').slam_titles.sum(),t.slam_titles.sum()]:assert x==94,x
assert len(r)==231 and int(r.played.sum())==229 and not r.match_id.duplicated().any()
assert int(r.query('played and slam').shape[0])==75
for _, row in s.iterrows():
 i=row.player_id; pr=p[p.player_id==i]; er=e[e.player_id==i]; assert len(pr[pr.played])==row.played_matches; assert pr[pr.played].win.sum()==row.wins; assert er.title.sum()==row.slam_titles; assert len(er)==row.slam_entries
 counts=er[er.title].groupby('year').size().reindex(range(1968,2025),fill_value=0); roll=counts.rolling(3).sum();assert roll.max()==row.peak_3yr_titles; assert '; '.join(f'{y-2}-{y}' for y in roll[roll.eq(roll.max())].index)==row.peak_windows
for _, row in m[m.observed_season].iterrows():
 pr=p[(p.player_id==row.player_id)&(p.year==row.year)]; er=e[(e.player_id==row.player_id)&(e.year==row.year)]; assert len(pr)==row.recorded_matches; assert er.title.sum()==row.slam_titles;assert len(er)==row.slam_entries
for _, row in sf.iterrows():
 pr=p[(p.player_id==row.player_id)&(p.year==row.year)&(p.surface==row.surface)]; er=e[(e.player_id==row.player_id)&(e.year==row.year)&(e.surface==row.surface)];
 if row.scope=='slam':pr=pr[pr.slam]
 played=pr[pr.played];assert len(played)==row.played_matches and played.win.sum()==row.wins and er.title.sum()==row.slam_titles and len(er)==row.slam_entries
assert e.query('player_id==104745 and year==2008').title.sum()==2
assert e.query('player_id==104745 and surface=="Clay"').title.sum()==14
if len(sys.argv)>1:
 with zipfile.ZipFile(sys.argv[1]) as z:
  fs=sorted(n for n in z.namelist() if re.search(r'atp_matches_\d{4}\.csv$',n)); d=pd.concat([pd.read_csv(z.open(n),low_memory=False) for n in fs],ignore_index=True)
 assert len(fs)==57 and len(d)==194996 and len(d.columns)==49 and not d.duplicated(['tourney_id','match_num']).any()
 original=d[d.winner_id.isin(ids)|d.loser_id.isin(ids)].copy(); assert len(original)==6764; assert set(original.tourney_id.astype(str)+'_'+original.match_num.astype(str))==set(raw.match_id)
 assert len(original[original.tourney_level.eq('G')])==1820
 finals=original[(original.tourney_level=='G')&(original['round']=='F')&original.winner_id.isin(ids)]; assert len(finals)==94
 print('Original archive: 57 files / 194996 matches / 49 fields / exact selected match-ID set / 94 selected Slam titles: PASS')
print('V2 audit: 273 matrix cells, 6764 matches, 6995 player rows, 373 Slam entries, 94 titles, 653 surface groups, 229 played rivalries / 75 Slam: PASS')
print('Player totals, peak ties, annual counts, surface weighted counts, key uniqueness: PASS')

# The narrative opening uses actual points, reconstructed from serve and return totals.
import csv
from pathlib import Path
with (Path(__file__).resolve().parents[1]/'data'/'rivalry_matches.csv').open() as stream:
    match=next(r for r in csv.DictReader(stream) if r['match_id']=='2019-540_226')
assert match['score']=='7-6(5) 1-6 7-6(4) 4-6 13-12(3)' and float(match['minutes'])==297
w=float(match['w_1stWon'])+float(match['w_2ndWon'])
l=float(match['l_1stWon'])+float(match['l_2ndWon'])
assert w+float(match['l_svpt'])-l==204
assert l+float(match['w_svpt'])-w==218
print('2019 Wimbledon final score, duration and point totals: PASS')
