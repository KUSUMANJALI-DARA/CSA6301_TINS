"""CSA63 Experiment 3: Security policy governance checklist
Educational offline/simulated lab. Use only authorized data and systems.
"""

controls = {'MFA enabled':True,'Backups tested':False,'Incident plan reviewed':True,'Access reviewed':False}
for control, done in controls.items(): print(f'{control}: {"PASS" if done else "GAP"}')
print('Total gaps:', sum(not v for v in controls.values()))
