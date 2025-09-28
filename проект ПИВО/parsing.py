import requests
# https://www.nike.com/de/w/mercurial-football-schuhe-1gdj0z4f1bzy7ok
link = "https://api.coindesk.com/v1/bpi/currentprice.json"
# https://www.sportmaster.ru/catalog/vidy_sporta_/beg_po_bezdorozhyu/      спортмастер

# REQUEST_HEADERS = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
#                        'AppleWebKit/537.36 (KHTML, like Gecko) '
#                        'Chrome/91.0.4472.77 Safari/537.36',
# }

html = requests.get(link)


print(html)