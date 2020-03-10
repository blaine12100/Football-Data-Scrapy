# -*- coding: utf-8 -*-

# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html

from pymongo import MongoClient
from Scraper_Project_ML.settings import *


class ScraperProjectMlPipeline(object):

    # Pipeline To Store Data in MongoDB for Both the League Table and Competittion Table
    def __init__(self):
        self.client = MongoClient(DATABASE_IP_LEAGUE, DATABASE_PORT_LEAGUE)
        self.db = self.client[DATABASE_NAME_LEAGUE]
        self.league_collection = self.db[DATABASE_COLLECTION_LEAGUE]
        self.competition_collection = self.db[DATABASE_COMPETITION_LEAGUE]

    def process_item(self, item, spider):

        # print(f"item received from league pipeline is {item}")

        if item["collection_name"] == "League":
            print("League Table")
            self.league_collection.insert_one(dict(item))

        elif item["collection_name"] == "Competition":
            print("Competition Table")
            self.competition_collection.insert_one(dict(item))


class CompetitionPipeline(object):
    def __init__(self):
        self.client = MongoClient(DATABASE_IP_LEAGUE, DATABASE_PORT_LEAGUE)
        self.db = self.client[DATABASE_NAME_LEAGUE]

    def process_item(self, item, spider):

        print(
            f"item received from competition pipeline is {item} with collection {self.league_collection}"
        )

        self.league_collection.insert_one(dict(item))

