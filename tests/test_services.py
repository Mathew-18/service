import hashlib
import json
from pathlib import Path
import unittest
from lxml import html
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / "data/service-catalogue.json").read_text())
BASE = json.loads((ROOT / "review/services-baseline.json").read_text())
NAMES = ["Construction","Office Infrastructure","Renovation","Interior Design","Carpentry","Partitions","Vinyl Flooring","Painting & Finishing"]
def document(path):
    return html.parse(str(ROOT / path), html.HTMLParser(encoding="utf8"))

class ServiceTests(unittest.TestCase):
    def test_freeze_and_legacy_anchors(self):
        for path, expected in BASE["frozen"].items():
            self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(), expected)
        for path, ids in BASE["anchors"].items():
            actual = document(path).xpath('//*[@id]/@id')
            self.assertFalse(set(ids)-set(actual), path)
            self.assertEqual(len(actual), len(set(actual)), path)

    def test_catalogue_and_local_photography(self):
        self.assertEqual([v["name"] for v in CATALOG.values()], NAMES)
        self.assertEqual([len(v["items"]) for v in CATALOG.values()], [8,8,8,8,7,8,9,9])
        landing = document("services/All_services.html")
        self.assertEqual(landing.xpath('//*[@id="detailed"]//h3/a/text()'), NAMES)
        for v in CATALOG.values():
            path = "services/"+v["page"]
            doc = document(path)
            self.assertEqual(doc.xpath("//main//h1/text()"),[v["name"]])
            self.assertEqual(doc.xpath('//*[@id="scope"]//h3/text()'),[i["name"] for i in v["items"]])
            self.assertEqual(doc.xpath('//*[@id="scope"]//article/p/text()|//*[@id="scope"]//article/div/p/text()'),[i["description"] for i in v["items"]])
            self.assertEqual(len(doc.xpath('//main//form[@data-whatsapp="https://wa.me/919042356696"]')),1)
            for img in doc.xpath('//main//img[@srcset and contains(@src,"/images/services/")]'):
                self.assertTrue(img.get("alt"))
                for candidate in img.get("srcset").split(","):
                    src,width=candidate.strip().split()
                    with Image.open((ROOT/path).parent/src) as im:
                        self.assertEqual(im.width,int(width[:-1]))
                        im.verify()
        self.assertEqual(len(list((ROOT/"assets/images/services").rglob("*.webp"))),164)

    def test_editable_dropdown_labels(self):
        for path in json.loads((ROOT/"data/site.json").read_text())["pages"]:
            if path not in BASE["frozen"]:
                self.assertEqual(document(path).xpath('//*[@id="dh-service-links"]//a/text()'),["All Services",*NAMES])
