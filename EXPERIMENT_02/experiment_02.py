"""CSA63 Experiment 2: Authorized vulnerability exposure assessment
Educational offline/simulated lab. Use only authorized data and systems.
"""

assets = [{'name':'Test-Web','severity':'High','internet_facing':'Yes'}, {'name':'Lab-PC','severity':'Low','internet_facing':'No'}]
for a in assets:
    risk = 'HIGH' if a['severity']=='High' and a['internet_facing']=='Yes' else 'REVIEW' if a['severity']=='High' or a['internet_facing']=='Yes' else 'LOW'
    print(a['name'], '=>', risk)
