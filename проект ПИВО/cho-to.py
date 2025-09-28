import requests

response = requests.get('fra1::tgpdl-1759089139174-ff5e32c828bd')
code = response.status_code
# data = response.json()
print(code)
# print(data['conversion_rates']['RUB'])

