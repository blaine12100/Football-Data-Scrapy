import scrapy
import fuzzywuzzy


class NewManagerData(scrapy.Spider):

    """
    Spider to scrape the data related to manager stats for a particular season using transfermarket search functionality
    and getting the leads and matching the partial matches using fuzzy logic
    """

    name = "Manager_Schedule"

    base_url = (
        "https://www.transfermarkt.co.in/schnellsuche/ergebnis/schnellsuche?query="
    )

    manager_ids = [
        "Roberto Martínez",
        "David Moyes",
        "Martin Jol",
        "Michael Laudrup",
        "Paolo Di Canio",
        "Chris Hughton",
        "Arsène Wenger",
        "Malky Mackay",
        "Paul Lambert",
        "Steve Clarke",
        "Sam Allardyce",
        "Brendan Rodgers",
        "Mark Hughes",
        "Mauricio Pochettino",
        "Ian Holloway",
        "José Mourinho",
        "André Villas-Boas",
        "Steve Bruce",
        "Alan Pardew",
        "Manuel Pellegrini",
        "Kevin Ball",
        "Gustavo Poyet",
        "Keith Millen",
        "Tony Pulis",
        "René Meulensteen",
        "Keith Downing",
        "Tim Sherwood",
        "David Kerslake",
        "Ole Gunnar Solskjaer",
        "Pepe Mel",
        "Garry Monk",
        "Felix Magath",
        "John Carver",
        "Neil Adams",
        "Ryan Giggs",
        "Harry Redknapp",
        "Louis van Gaal",
        "Alan Irvine",
        "Nigel Pearson",
        "Ronald Koeman",
        "Sean Dyche",
        "Neil Warnock",
        "Rob Kelly",
        "Chris Ramsey",
        "Dick Advocaat",
        "Quique Sánchez Flores",
        "Claudio Ranieri",
        "Alex Neil",
        "Eddie Howe",
        "Steve McClaren",
        "Slaven Bilic",
        "Jürgen Klopp",
        "Kevin MacDonald",
        "Rémi Garde",
        "Alan Curtis",
        "Steve Holland",
        "Guus Hiddink",
        "Francesco Guidolin",
        "Rafael Benítez",
        "Eric Black",
        "David Unsworth",
        "Mike Phelan",
        "Aitor Karanka",
        "Walter Mazzarri",
        "Pep Guardiola",
        "Claude Puel",
        "Antonio Conte",
        "Bob Bradley",
        "Marco Silva",
        "Paul Clement",
        "Craig Shakespeare",
        "Steve Agnew",
        "David Wagner",
        "Mauricio Pellegrino",
        "Frank de Boer",
        "Roy Hodgson",
        "Michael Appleton",
        "Gary Megson",
        "Leon Britton",
        "Carlos Carvalhal",
        "Eddie Niedzwiecki",
        "Javi Gracia",
        "Darren Moore",
        "Maurizio Sarri",
        "Nuno Espírito Santo",
        "Slavisa Jokanovic",
        "Unai Emery",
        "Kelvin Davis",
        "Ralph Hasenhüttl",
        "Mark Hudson",
        "Jan Siewert",
        "Mike Stowell",
        "Scott Parker",
        "Daniel Farke",
        "Graham Potter",
        "Chris Wilder",
        "Dean Smith",
        "Freddie Ljungberg",
        "Hayden Mullins",
        "Duncan Ferguson",
        "Carlo Ancelotti",
        "Mikel Arteta",
    ]

    sample_list = "Carlo+Ancelotti"

    new_url = base_url + sample_list

    def start_requests(self):

        # print(self.urls + self.years_list[0])

        # Get Data for Past 6 Years
        # for item in self.years_list:
        #     # print(item)
        #     yield scrapy.Request(
        #         url=self.urls + item, callback=self.parse, meta={"season": item}
        #     )

        print(self.new_url)

        yield scrapy.Request(url=self.new_url, callback=self.parse)

        # yield scrapy.Request(
        #     url=self.urls + self.years_list[0],
        #     callback=self.parse,
        #     meta={"season": self.years_list[0]},

    def parse(self, response):

        """
        So the logic was to scrape the search results page and get a list of all managers along with their
        urls

        Then using a library such as fuzzywuzzy to get the url of the manager whose name is most simillar to the search results search query
        Using this then we can go forward and scrape the table that we need(Coz fuzzywuzzy lib using something called
        fuzzy logic using which it is very good at partial matching of stuff)
        """

        # for item in response.xpath(
        #     "/html/body/div[2]/div[9]/div/div/div[2]/div/table/tbody/tr"
        # ):
        #     new_name = item

        #     print(new_name)

        # #yw2 > table:nth-child(2) > tbody:nth-child(2) > tr:nth-child(1) > td:nth-child(1) > table:nth-child(1) > tbody:nth-child(1) > tr:nth-child(1) > td:nth-child(1) > a:nth-child(1)
        # yw2 > table:nth-child(2) > tbody:nth-child(2) > tr:nth-child(1) > td:nth-child(1) > table:nth-child(1) > tbody:nth-child(1) > tr:nth-child(1) > td:nth-child(2)

        # print(
        #     response.css(
        #         "yw2 > table:nth-child(2) > tbody:nth-child(2) > tr:nth-child(1) > td:nth-child(1) > table:nth-child(1) > tbody:nth-child(1) > tr:nth-child(1) > td:nth-child(2)"
        #     )
        # )
        # for item in response.css("#yw2 > table:nth-child(2) > tbody:nth-child(2)"):
        #     first_child = item.css(
        #         "td:nth-child(1) > table:nth-child(1) > tbody:nth-child(1) > tr:nth-child(1) > td:nth-child(2)"
        #     )
        #     print(first_child)
        # td[@class='no-border-links hauptlink']
