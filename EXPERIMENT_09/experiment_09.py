"""CSA63 Experiment 9: Threat intelligence lifecycle activity tagging
Educational offline/simulated lab. Use only authorized data and systems.
"""

activities=['Define collection requirement','Gather threat feeds','Normalize indicators','Analyze campaign','Share report','Review effectiveness']
for a in activities:
    t='Planning' if 'requirement' in a else 'Collection' if 'Gather' in a else 'Processing' if 'Normalize' in a else 'Analysis' if 'Analyze' in a else 'Dissemination' if 'Share' in a else 'Feedback'
    print(a, '=>', t)
