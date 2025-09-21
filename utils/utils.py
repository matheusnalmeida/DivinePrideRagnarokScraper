from enums.regions import Region
from exceptions.set_server_error import SetServerError
from models.enviroment import Enviroment
from models.monster_search_page_info import MonsterSearchPageInfo
from bs4 import BeautifulSoup
from bs4.element import PageElement
import requests
from urllib.parse import urlparse, parse_qs
import os

def loadMonsterInitialInfo() -> MonsterSearchPageInfo:
    enviroment = Enviroment()
    session = requests.Session()

    #Load Cookie and Set Region
    session.get(enviroment.base_url)
    set_region_response = session.post(enviroment.url_set_server(Region.Brazil))
    if set_region_response.status_code != 200 or set_region_response.json()['ErrorCode'] != 0:
        raise SetServerError()

    initial_request = session.get(enviroment.url_monster + enviroment.url_query_page)
    initial_content = initial_request.text
    soup = BeautifulSoup(initial_content, "html.parser")

    page_navigation_ul = soup.find('ul', attrs={"class": "pagination"})
    last_page_anchor = page_navigation_ul.findAll('a')[-1]
    last_page_url = last_page_anchor['href']

    parsed_url = urlparse(last_page_url)
    query_params = parse_qs(parsed_url.query)

    lastPage = int(query_params.get('Page', [''])[0])

    return MonsterSearchPageInfo(session, lastPage)

def is_empty_text(text: str) -> bool:
    return text is None or text == ''

def clean_text(text: str) -> str:
    clean_text = text.replace('\n', '').replace('\r', '').replace(',', '')
    return clean_text.strip()

def get_page_element_text(element: PageElement) -> str:
    if element is None:
        return ''    
    return clean_text(element.text)

def is_float(text: str):
    if is_empty_text(text):
        return False
    
    try:
        float(text)
        return True
    except ValueError:
        return False
    
def delete_file(file_path: str):
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
            print(f"File '{file_path}' deleted successfully.")
        except PermissionError:
            print(f"Permission denied: Unable to delete '{file_path}'.")
        except Exception as e:
            print(f"An error occurred while deleting '{file_path}': {e}")