import json,sys
r=json.loads(sys.stdin.read())
print(r['n'],r['d'],r['m'],'count',r['count'],'reg',r['n_regular'],'bestR %.10f'%r.get('best_regular_float',-1),'bestI %.10f'%r.get('best_irregular_float',-1),'gap %.3e'%r.get('gap_irr_minus_reg_float',0),r.get('verdict'),'#regmax',len(r.get('regular_maximizers',[])),'#irrmax',len(r.get('irregular_maximizers',[])),'t',r['wall_seconds'])
