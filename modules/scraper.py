from lxml import html
from lxml.etree import ElementTree
from constants import *
import requests
from urllib.parse import urljoin
import re

class ScrapeEssayList:
    def __init__(self, website, url, container):
        self.website = website
        self.tree = html.fromstring(requests.get(url).content)
        self.url = url
        self.container = container
    
    def run(self):
        if self.website == "freeessays.cc":
            self._freeessays()
        elif self.website == "123helpme.com":
            self._123helpme()
    
    def _freeessays(self):
        print(f"[x] scraping essay list from {self.url} ...")
        essay_section = self.tree.xpath(FREE_ESSAYS_LIST_OF_ESSAYS)
        if essay_section:
            essays = essay_section[0].xpath(".//a")
            for a in essays:
                self.container["title"].append(a.text_content().strip())
                self.container["url"].append(urljoin(self.url, a.get("href")))
                #self.container["essay"].append(ScrapeEssayContent(urljoin(self.url, a.get("href"))).run())
        print(f"[/] done scraping essays from {self.url}")
         
    def _123helpme(self):
        print(f"[x] scraping essay list from {self.url} ...")
        m = re.match(
            r"(https://web\.archive\.org/web/\d+[a-z_]*/)(https?://[^/]+)",
            self.url
        )
        wayback_root = m.group(1) + m.group(2)
        base = wayback_root + "/"

        for td in self.tree.xpath("//tr[td[3][@bgcolor='#ff6666']]/td[1]"):
            self.container["title"].append(td.text_content().strip())
        
        for a in self.tree.xpath("//tr[td[3][@bgcolor='#ff6666']]/td[4]/span/a"):
            url = base+a.get("href").lstrip("/")
            self.container["url"].append(url)
            #self.container["essay"].append(ScrapeEssayContent(url).run())
        print(f"[/] done scraping essays from {self.url}")
        
class ScrapeEssayContent:
    def __init__(self, url):
        self.tree = html.fromstring(requests.get(url).content)
    
    def run(self):
        try:
            content = max(
                (
                    elem
                    for elem in self.tree.xpath("//p | //font | //div")
                    if len(elem.text_content().strip()) > 1000
                ),
                key=lambda e: len(e.text_content())
            )

            return content
        except:
            return ""

    
