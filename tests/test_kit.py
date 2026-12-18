import argparse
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

    def test_original_prompts_include_approved_style_and_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            manifest = ROOT/'examples/original_garden/manifest.json'
            kit.prompts(argparse.Namespace(manifest=manifest, out=out))
            profile = kit.load(ROOT/'style/profile.json')
            self.assertEqual((out/'approved_style_anchor.webp').read_bytes(), (ROOT/profile['anchor']).read_bytes())
            with Image.open(out/'approved_style_anchor.webp') as im:
                self.assertGreater(im.width, 1000)
                self.assertAlmostEqual(im.width/im.height, 16/9, places=2)
            inputs = kit.load(out/'style_inputs.json')
            self.assertEqual(inputs['profile'], 'traditional-cel-v5')
            self.assertEqual(len(inputs['image_inputs']), 25)
            for entry in inputs['image_inputs']:
                text = (out/entry['prompt']).read_text()
                self.assertIn(profile['visual_direction'], text)
                self.assertIn('approved_style_anchor.webp', text)
                self.assertTrue((out/entry['style_reference']).exists())
            self.assertIn(profile['negative_direction'], (out/'video_prompt.txt').read_text())
            for prompt in (out/'shot_prompts').glob('*.txt'):
                self.assertIn(profile['visual_direction'], prompt.read_text())
                self.assertIn('approved START PNG', prompt.read_text())

    def test_reference_and_custom_style_unaffected(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            kit.prompts(argparse.Namespace(manifest=ROOT/'examples/reference_forest/manifest.json', out=out/'reference'))
            self.assertFalse((out/'reference/approved_style_anchor.webp').exists())
            self.assertNotIn('traditional-cel-v5', (out/'reference/video_prompt.txt').read_text())
            plan = kit.load(ROOT/'examples/original_garden/manifest.json')
            plan['style_profile'] = 'custom'
            plan['style'] = 'User-approved custom pastel style'
            manifest = out/'custom.json'
            kit.write_json(manifest, plan)
            kit.prompts(argparse.Namespace(manifest=manifest, out=out/'custom'))
            self.assertFalse((out/'custom/approved_style_anchor.webp').exists())
            prompt = (out/'custom/video_prompt.txt').read_text()
            self.assertIn(plan['style'], prompt)
            self.assertNotIn('traditional-cel-v5', prompt)

    def test_sheet(self):
        items=[{'image':Image.new('RGB',(320,180),(20,80,50)), 'label':'01 TEST','caption':'Frame','stamp':'0.00s'}]
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'test.png'
            kit.make_sheet(items,p,'TEST','Synthetic layout test','Not generated art',cols=1,cell=320)
            with Image.open(p) as im: self.assertEqual(im.size[0],368)

if __name__=='__main__': unittest.main()
