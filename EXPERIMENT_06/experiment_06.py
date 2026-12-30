"""CSA63 Experiment 6: Phishing URL indicator scoring
Educational offline/simulated lab. Use only authorized data and systems.
"""

urls=['https://secure-bank-login.example/verify','https://www.example.org/home']
for url in urls:
    score=sum([1 for term in ['login','verify','secure-'] if term in url.lower()]) + (1 if '@' in url else 0) + (1 if url.count('-')>=2 else 0)
    print(url, 'score=', score, 'assessment=', 'SUSPICIOUS' if score>=2 else 'LOW INDICATORS')
