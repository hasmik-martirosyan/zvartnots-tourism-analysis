"""Download the missing raw files into data/raw/ (existing files are not changed).

Run: python scripts/fetch_sources.py (internet needed)
"""
import gzip
import time
import urllib.request
from pathlib import Path

RAW = Path(__file__).resolve().parent.parent / 'data' / 'raw'
HEADERS = {'User-Agent': 'YSU-student-research-project/1.0 (educational)'}

FILES = {
    'armstat/inbound_tourists_by_country.xlsx': 'https://armstat.am/file/doc/99571408.xlsx',
    'armstat/inbound_outbound_by_quarter.xls': 'https://armstat.am/file/doc/99572828.xls',
    'geostat/visitors_by_citizenship.xlsx': 'https://geostat.ge/media/83756/0505EN0205_Visitors-by-country-of-citizenship.xlsx',
    'wikipedia/visa_policy_armenia.html': 'https://en.wikipedia.org/wiki/Visa_policy_of_Armenia',
    'wikipedia/armenians.html': 'https://en.wikipedia.org/wiki/Armenians',
    'wikipedia/low_cost_airlines.html': 'https://en.wikipedia.org/wiki/List_of_low-cost_airlines',
    'countries/countries_mledoze.json': 'https://raw.githubusercontent.com/mledoze/countries/master/countries.json',
    'worldbank/population.json': 'https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?date=2018:2024&format=json&per_page=20000',
    'worldbank/gdp_pc_ppp.json': 'https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD?date=2018:2024&format=json&per_page=20000',
}

# Fixed list of the 39 archive versions used in the analysis
SNAPSHOTS = ['20190331103710', '20190418070554', '20190824082424', '20200221033400', '20200501115443', '20200925095212',
             '20201112003430', '20210324014642', '20210409181856', '20210624043056', '20210722022236', '20220211123326',
             '20220330020059', '20220422234043', '20220601170721', '20220718051534', '20221208163055', '20230213084146',
             '20230307102210', '20230404105906', '20230929094234', '20231117222726', '20240307014038', '20240524004156',
             '20240611211236', '20240802223424', '20240917130438', '20241108211553', '20241203025045', '20250124094750',
             '20250206054500', '20250307183950', '20250430091135', '20250523141742', '20250703024830', '20250804214020',
             '20250907122142', '20251112040809', '20251216155229']
PAGE = 'https://en.wikipedia.org/wiki/Zvartnots_International_Airport'


def download(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as response:
        data = response.read()
    return gzip.decompress(data) if data[:2] == b'\x1f\x8b' else data     # some archive pages are gzip compressed


def save(relative_path, url):
    path = RAW / relative_path
    if path.exists():
        print('exists    ', relative_path)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(download(url))
    print('downloaded', relative_path)


def main():
    for relative_path, url in FILES.items():
        save(relative_path, url)
    for stamp in SNAPSHOTS:
        # 'id_' returns the page without the Wayback toolbar
        save(f'wayback/zvartnots_{stamp}.html', f'https://web.archive.org/web/{stamp}id_/{PAGE}')
        time.sleep(0.5)


if __name__ == '__main__':
    main()
