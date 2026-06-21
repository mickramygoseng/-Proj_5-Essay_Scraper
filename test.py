from constants import *
from lxml import html
from lxml.etree import ElementTree
import requests

page = requests.get(
    "https://web.archive.org/web/20030715184025id_/http://www.freeessays.cc/db/40/rcj127.shtml"
)

tree = html.fromstring(page.content)
tree_obj = ElementTree(tree)

best = max(
    (
        elem
        for elem in tree.xpath("//p | //font | //div")
        if len(elem.text_content().strip()) > 1000
    ),
    key=lambda e: len(e.text_content())
)

path = tree_obj.getpath(best)

print("\n\n",best.text_content().strip())