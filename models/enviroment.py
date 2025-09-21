class Enviroment:

    def __init__(self):
        self.base_url = 'https://www.divine-pride.net/'
        self.url_monster = f"{self.base_url}database/monster"
        self.__base_url_set_server = f"{self.base_url}Api/Regions/SetServer/"
        self.url_query_page = '?Page='

    def url_set_server(self, server: str) -> str:
        return f"{self.__base_url_set_server}{server}"