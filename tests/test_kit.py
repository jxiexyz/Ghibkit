import copy
import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
import kit

ROOT=Path(__file__).resolve().parents[1]

class KitTest(unittest.TestCase):
    def test_reference_validation(self):
        p=kit.load(ROOT/'examples/reference_forest/manifest.json')
        self.assertEqual(len(kit.validate(p)['shots']),16)
        self.assertEqual(sum(len(s['panels']) for s in p['shots']),24)

    def test_original_validation(self):
        p=kit.load(ROOT/'examples/original_garden/manifest.json')
        kit.validate(p)
        self.assertEqual(sum(len(s['panels']) for s in p['shots']),25)
        broken=copy.deepcopy(p); broken['shots'][4]['state_in']='teleported'
        with self.assertRaises(ValueError): kit.validate(broken)
        broken=copy.deepcopy(p); broken['shots'][2]['panels'][0]['role']='action'
        with self.assertRaises(ValueError): kit.validate(broken)
        broken=copy.deepcopy(p); broken['shots'][2]['start']+=.5
        with self.assertRaises(ValueError): kit.validate(broken)
        broken=copy.deepcopy(p); broken['shots'][4]['panels'][0]['time']=30
        with self.assertRaises(ValueError): kit.validate(broken)

    def test_sheet(self):
        items=[{'image':Image.new('RGB',(320,180),(20,80,50)), 'label':'01 TEST','caption':'Frame','stamp':'0.00s'}]
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'test.png'
            kit.make_sheet(items,p,'TEST','Synthetic layout test','Not generated art',cols=1,cell=320)
            with Image.open(p) as im: self.assertEqual(im.size[0],368)

if __name__=='__main__': unittest.main()
