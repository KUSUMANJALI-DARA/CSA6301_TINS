"""CSA63 Experiment 4: VPN confidentiality demonstration
Educational offline/simulated lab. Use only authorized data and systems.
"""

message = 'User login data'
tunnel_payload = '[ENCRYPTED VPN PAYLOAD]'
print('Original data:', message)
print('Public network sees:', tunnel_payload)
print('Authorized VPN endpoint decrypts to:', message)
print('Demo only: no real encryption or network tunnel created.')
