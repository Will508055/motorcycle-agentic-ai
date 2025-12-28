import cloudscraper
from bs4 import BeautifulSoup
import geocoder
from geopy.geocoders import Nominatim
import sys
import inspect

def indian_scout_bobber_info():
     url='https://www.indianmotorcycle.media/product/2026-indian-scout-bobber/'
     scraper = cloudscraper.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
     html = scraper.get(url).content
     soup = BeautifulSoup(html, 'html.parser')
     post_divs = soup.select('div.post-content')
     text = ''
     for idx, div in enumerate(post_divs, start=1):
         text += div.get_text().replace('\n', ' ')
     return text

def indian_sport_scout_rt_info():
    url='https://www.indianmotorcycle.media/product/2026-indian-sport-scout-rt/'
    scraper = cloudscraper.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
    html = scraper.get(url).content
    soup = BeautifulSoup(html, 'html.parser')
    post_divs = soup.select('div.post-content')
    text = ''
    for idx, div in enumerate(post_divs, start=1):
        text += div.get_text().replace('\n', ' ')
    return text

def indian_super_scout_info():
    url='https://www.indianmotorcycle.media/product/2026-indian-super-scout/'
    scraper = cloudscraper.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
    html = scraper.get(url).content
    soup = BeautifulSoup(html, 'html.parser')
    post_divs = soup.select('div.post-content')
    text = ''
    for idx, div in enumerate(post_divs, start=1):
        text += div.get_text().replace('\n', ' ')
    return text

def get_zip_code():
    ip_loc = geocoder.ip('me')
    lat, long = ip_loc.latlng
    geolocator = Nominatim(user_agent="zip_code_locator")
    location = geolocator.reverse((lat, long), language='en')
    return location.raw['address']['postcode']

def motorcycle_prices(motorcycle):
    url = f'https://motohunt.com/motorcycles-for-sale?sort=&st=&t=&pid=&qid=&premid=&loc={get_zip_code()}\
        &rad=50&new=on&used=on&dealer=on&owner=on&price_from=&price_to=&year_from=&year_to=\
        &mileage_from=&mileage_to=&q={motorcycle.replace(' ', '+')}&make=&modelid=&trimid=&style=&category=&origin=\
        &displacement_from=&displacement_to=&seatheight_from=&seatheight_to='
    scraper = cloudscraper.create_scraper(browser={'browser': 'firefox','platform': 'windows','mobile': False})
    html = scraper.get(url).content
    soup = BeautifulSoup(html, 'html.parser')
    post_divs = soup.select('div.card-body.nolinkcolor')
    text = ''
    for idx, div in enumerate(post_divs, start=1):
        text += div.get_text().replace('\n', ' ')
    return text

# list of functions defined in this module (function types)
functions = [obj for name, obj in inspect.getmembers(sys.modules[__name__], inspect.isfunction)
             if obj.__module__ == sys.modules[__name__].__name__]

# list of functions defined in this module (string types)
function_names = [func.__name__ for func in functions]