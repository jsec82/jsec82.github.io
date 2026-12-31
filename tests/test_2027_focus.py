"""Public 2027 focus: no removed challenge content, honest evidence, bilingual parity."""
from pathlib import Path
import re, json, unittest, xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
class Focus2027(unittest.TestCase):
 def test_archived_challenge_content_not_served(self):
  forbidden=re.compile(r"advent.of.cyber|ohsint|fakebank|tryhackme|\bctfs?\b",re.I)
  for f in DIST.rglob('*'):
   if f.is_file():
    self.assertIsNone(forbidden.search(f.relative_to(DIST).as_posix()),str(f))
    if f.suffix in ('.html','.xml','.css','.js'):
     self.assertIsNone(forbidden.search(f.read_text(encoding='utf-8')),str(f))
  for f in (ROOT/'content').glob('*.json'):
   self.assertIsNone(forbidden.search(f.read_text(encoding='utf-8')),str(f))
 def test_roadmap_order_status_and_focus(self):
  for loc,parked in (('', 'Buiten 2027'),('en/', 'Beyond 2027')):
   road=(DIST/loc/'roadmap/index.html').read_text(encoding='utf-8')
   home=(DIST/loc/'index.html').read_text(encoding='utf-8')
   positions=[road.index(f'id="{id}"') for id in ('securityplus','sc300','ab650','sc401')]
   self.assertEqual(positions,sorted(positions))
   self.assertNotIn('id="az900"',road)
   sc500=road.split('id="sc500"',1)[1].split('</article>',1)[0]
   self.assertIn(parked,sc500);self.assertNotIn('class="pill completed"',sc500)
   self.assertIn('data-track="learning" id="sc500"',road)
   for id in ('ab650','sc401'):
    self.assertIn('roadmap/index.html#'+id,home)
   work=(DIST/loc/'projects/index.html').read_text(encoding='utf-8')
   self.assertIn('data-group-filter="case"',work)
   self.assertIn('data-group-filter="project"',work)
   self.assertIn('data-group="case"',work)
   self.assertIn('data-group="project"',work)
   self.assertIn('group=case',home)
   self.assertEqual(home.count('class="group-card"'),3)
 def test_preserved_public_records_and_no_private_case_claims(self):
  records=json.loads((ROOT/'content/projects.json').read_text())
  self.assertEqual({p['slug'] for p in records},{'md102-autopilot-esp','identity-detection-roadmap'})
  self.assertEqual({p['slug']:p['status'] for p in records},{'md102-autopilot-esp':'in-progress','identity-detection-roadmap':'roadmap'})
  for loc in ('','en/'):
   road=(DIST/loc/'roadmap/index.html').read_text()
   for id in ('securityplus','sc300','ab650','sc401'):
    part=road.split('id="'+id+'"',1)[1].split('</article>',1)[0]
    self.assertNotIn('class="pill completed"',part)
if __name__=='__main__':unittest.main()
