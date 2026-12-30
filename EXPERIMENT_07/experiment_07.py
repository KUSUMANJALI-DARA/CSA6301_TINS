"""CSA63 Experiment 7: ELK-style parsing, indexing and aggregation
Educational offline/simulated lab. Use only authorized data and systems.
"""

logs=['2026-01-01 INFO user_login alice','2026-01-01 WARN failed_login bob','2026-01-01 WARN failed_login bob']
index=[]
for line in logs:
    parts=line.split(); index.append({'date':parts[0],'level':parts[1],'event':parts[2],'user':parts[3]})
counts={}
for row in index: counts[row['event']]=counts.get(row['event'],0)+1
print('Indexed records:', index); print('Aggregations:', counts)
