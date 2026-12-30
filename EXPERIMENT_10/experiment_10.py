"""CSA63 Experiment 10: Stateful inspection firewall simulation
Educational offline/simulated lab. Use only authorized data and systems.
"""

packets=[{'src':'A','dst':'B','state':'NEW'},{'src':'B','dst':'A','state':'ESTABLISHED'},{'src':'C','dst':'D','state':'NEW'}]
allowed=set()
for p in packets:
    if p['state']=='NEW': allowed.add((p['src'],p['dst'])); decision='ALLOW new outbound'
    elif (p['dst'],p['src']) in allowed: decision='ALLOW return traffic'
    else: decision='DENY unexpected'
    print(p, '=>', decision)
