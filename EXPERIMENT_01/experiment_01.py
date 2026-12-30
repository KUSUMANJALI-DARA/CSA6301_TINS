"""CSA63 Experiment 1: Industry threat-intelligence application classifier
Educational offline/simulated lab. Use only authorized data and systems.
"""

reports = ['Banking ransomware incident','Hospital phishing campaign','Cloud service data leak']
keywords = {'Finance':['bank','payment'], 'Healthcare':['hospital','medical'], 'Cloud':['cloud','service']}
for report in reports:
    match = next((industry for industry, words in keywords.items() if any(w in report.lower() for w in words)), 'General')
    print(f'{report} -> {match}')
