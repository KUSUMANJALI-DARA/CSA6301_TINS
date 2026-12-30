"""CSA63 Experiment 8: Network segmentation access-policy simulation
Educational offline/simulated lab. Use only authorized data and systems.
"""

rules={('Guest','Server'):'DENY',('Staff','Server'):'ALLOW',('Guest','Internet'):'ALLOW'}
for request in [('Guest','Server'),('Staff','Server'),('Guest','Internet')]: print(request, '=>', rules.get(request,'DENY'))
