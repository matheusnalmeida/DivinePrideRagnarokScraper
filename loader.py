import json
from bs4 import BeautifulSoup, ResultSet
from bs4.element import PageElement
from models.enviroment import Enviroment
from models.monster_search_page_info import MonsterSearchPageInfo
from utils.utils import delete_file, get_page_element_text, is_empty_text, is_float, loadMonsterInitialInfo, clean_text
from models.monster import Monster

def create_monster(monster_td: ResultSet[PageElement]) -> Monster:
    health_text = get_page_element_text(monster_td[2].find('span'))
    attack_text = get_page_element_text(monster_td[3].find('span'))
    min_attack_text = None if is_empty_text(attack_text) else clean_text(attack_text.split('-')[0])
    max_attack_text = None if is_empty_text(attack_text) else clean_text(attack_text.split('-')[1])

    magic_attack_text = get_page_element_text(monster_td[4].find('span'))
    min_magic_attack = None if is_empty_text(magic_attack_text) else clean_text(magic_attack_text.split('-')[0])
    max_magic_attack = None if is_empty_text(magic_attack_text) else clean_text(magic_attack_text.split('-')[1])
    
    experience_text = get_page_element_text(monster_td[5].find('span'))
    job_experience_text = get_page_element_text(monster_td[6].find('span'))
    defense_text = get_page_element_text(monster_td[10].find('span'))
    magic_defense_text = get_page_element_text(monster_td[11].find('span'))
    resistence_text = get_page_element_text(monster_td[12].find('span'))
    magic_resistence_text = get_page_element_text(monster_td[13].find('span'))
    required_hit_text = get_page_element_text(monster_td[14].find('span'))
    required_flee_text = get_page_element_text(monster_td[15].find('span'))

    return Monster(
        level = int(get_page_element_text(monster_td[0])),
        name = get_page_element_text(monster_td[1].find('a')),
        health = float(health_text) if is_float(health_text) else None,
        minAttack = float(min_attack_text) if is_float(min_attack_text) else None,
        maxAttack = float(max_attack_text) if is_float(max_attack_text) else None,
        minMagicAttack = float(min_magic_attack) if is_float(min_magic_attack) else None,
        maxMagicAttack = float(max_magic_attack) if is_float(max_magic_attack) else None,
        experience = float(experience_text) if is_float(experience_text) else None,
        jobExperience = float(job_experience_text) if is_float(job_experience_text) else None,
        race = get_page_element_text(monster_td[7].find('span')),
        element = get_page_element_text(monster_td[8].find('span')),
        scale = get_page_element_text(monster_td[9].find('span')),
        defense = float(defense_text) if is_float(defense_text) else None,
        magicDefense = float(magic_defense_text) if is_float(magic_defense_text) else None,
        resistence = float(resistence_text) if is_float(resistence_text) else None,
        magicResistence = float(magic_resistence_text) if is_float(magic_resistence_text) else None,
        requiredHit = float(required_hit_text) if is_float(required_hit_text) else None,
        requiredFlee = float(required_flee_text) if is_float(required_flee_text) else None,
        type = get_page_element_text(monster_td[16])
    )

def load_monsters():
    enviroment = Enviroment()
    initialInfo: MonsterSearchPageInfo = loadMonsterInitialInfo()

    monsters = []
    for page in range(initialInfo.firstPage, initialInfo.lastPage + 1):
        full_url = enviroment.url_monster + enviroment.url_query_page + str(page)
        initial_request = initialInfo.session.get(full_url)
        initial_content = initial_request.text
        soup = BeautifulSoup(initial_content, "html.parser")

        monsters_rows = soup.find('tbody').find_all('tr')

        for monster_row in monsters_rows:
            monster_tds = monster_row.find_all('td')
            try:
                monsters.append(create_monster(monster_tds))
            except:
                print(f"Error on page {page} monster '{monster_tds[1].find('a').text}'")

        print(f"Page {page} processed!") 

    return monsters

if __name__ == "__main__":
    monsters = load_monsters()

    json_filename = "./output/monsters.json"
    delete_file(json_filename)
    with open(json_filename, 'w') as f:
        json.dump([ob.__dict__ for ob in monsters], f, indent=4)
