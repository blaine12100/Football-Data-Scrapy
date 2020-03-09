import scrapy


# class Fixture_Schedule(scrapy.spiders):

#     name = "Fixture_Schedule"

#     years_list = [item for item in range(2014, 2020)]

#     urls = "https://www.transfermarkt.com/premier-league/jahrestabelle/wettbewerb/GB1/saison_id/"

#     def first_request(self):

#         yield scrapy.Request(url=urls + years_list[0], callback=self.parse)

#     def parse(self, response):

#         print(response)


class QuotesSpider(scrapy.Spider):
    name = "quotes"

    def start_requests(self):
        urls = [
            "http://quotes.toscrape.com/page/1/",
            "http://quotes.toscrape.com/page/2/",
        ]
        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        page = response.url.split("/")[-2]
        filename = "quotes-%s.html" % page
        with open(filename, "wb") as f:
            f.write(response.body)
        self.log("Saved file %s" % filename)


class Fixture_Schedule(scrapy.Spider):

    name = "Fixture_Schedule"

    years_list = [str(item) for item in range(2014, 2020)]

    urls = "https://www.transfermarkt.com/premier-league/jahrestabelle/wettbewerb/GB1/saison_id/"

    base_url = "https://www.transfermarkt.com"

    def start_requests(self):

        print(self.urls + self.years_list[0])
        yield scrapy.Request(url=self.urls + self.years_list[0], callback=self.parse)

    def parse(self, response):

        # print(response)

        all_column_names = response.xpath(
            "/html/body/div[2]/div[10]/div[1]/div[2]/table/thead/tr/th/text()"
        ).getall()[1:]

        # Win/Loss/Draw/PointsPerMatch
        season_stats = response.xpath(
            "/html/body/div[2]/div[10]/div[1]/div[2]/table/tbody/tr/td/text()"
        ).getall()

        # Per Club Ranking for the season(Might be useful)
        season_ranking = response.xpath(
            "/html/body/div[2]/div[10]/div[1]/div[2]/table/tbody/tr/td[@class='rechts hauptlink']/text()"
        ).getall()

        # Name of the club in a particular season
        season_club_name = response.xpath(
            "/html/body/div[2]/div[10]/div[1]/div[2]/table/tbody/tr/td[@class='no-border-links hauptlink']/a/text()"
        ).getall()

        # To get the names for leagues/competition this club was invloved in and to follow this link to get it's data
        club_schedule_link = [
            self.base_url + i + "/plus/1#EL"
            for i in response.xpath(
                "/html/body/div[2]/div[10]/div[1]/div[2]/table/tbody/tr/td[@class='no-border-links hauptlink']/a/@href"
            ).getall()
        ]

        print(season_club_name, club_schedule_link)

        # for items in club_schedule_link:
        yield scrapy.Request(url=club_schedule_link[1], callback=self.schedule_parse)

    def schedule_parse(self, response):

        """
        Here we parse the competition names and include detail stats about the match that this particular team was involved in

        Right now the structure is more combined based,would need to convert this to loop based.(Should not be difficult since it 
        will all be a single indexed based rest all will be the same)

        Search For the pipelines also tomorrow once this single iteration is done.SHould work for all cases/seasons
        """

        print(f"Response for schedule is {response}")

        # Names for each competition
        all_competition_names = response.xpath(
            "/html/body/div[2]/div[10]/div[1]/div[@class='box']/div[@class='table-header']/h2/a/text()"
        ).getall()

        # Table Columns
        competition_columns = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/thead/tr/th/text()'
        ).getall()

        # MathcDay Info(Might not be the same)
        matchday_info = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[@class="zentriert"][1]/text()'
        ).getall()

        # Date Info
        date_info = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[2]/text()'
        ).getall()

        # Time Info
        time_info = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[@class="zentriert"][2]/text()'
        ).getall()

        # Home Team
        home_team = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[5]/a/text()'
        ).getall()

        # Away Team
        away_team = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[7]/a/text()'
        ).getall()

        # Formation
        formation = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[8]/text()'
        ).getall()

        # Coach For Match
        coach_for_match = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[9]/a/text()'
        ).getall()

        # Match_result
        match_result = response.xpath(
            '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[11]/a/span/text()'
        ).getall()

        # Match_Statistics_Link

        match_stats_link = [
            self.base_url + i
            for i in response.xpath(
                '/html/body/div[2]/div[10]/div/div[@class="box"]/div[@class="responsive-table"]/table/tbody/tr/td[11]/a/@href'
            ).getall()
        ]

        print(
            all_competition_names,
            competition_columns,
            matchday_info,
            date_info,
            time_info,
            home_team,
            away_team,
            match_result,
            match_stats_link,
            coach_for_match,
        )
