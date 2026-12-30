"""CSA63 Experiment 5: Strategic, tactical and operational intelligence classifier
Educational offline/simulated lab. Use only authorized data and systems.
"""

items = ['Threat group trend over years','Current malware campaign indicators','Block suspicious IP now']
for x in items:
    low=x.lower()
    level='Strategic' if 'years' in low or 'trend' in low else 'Tactical' if 'campaign' in low or 'indicators' in low else 'Operational'
    print(x, '=>', level)
