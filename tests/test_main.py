import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

def example(): return json.loads(Path('examples/input.json').read_text(encoding='utf-8'))

class Tests(unittest.TestCase):
    def test_closed(self):
        self.assertEqual(analyze(example()),{'satisfiable':True,'length':10,'start':10,'end':19})
    def test_open(self):
        self.assertEqual(analyze({'length':100,'range':'bytes=90-'})['length'],10)
    def test_suffix(self):
        self.assertEqual(analyze({'length':100,'range':'bytes=-5'})['start'],95)
    def test_oversize(self):
        self.assertEqual(analyze({'length':100,'range':'bytes=90-500'})['end'],99)
    def test_unsatisfied(self):
        self.assertFalse(analyze({'length':100,'range':'bytes=100-'})['satisfiable'])
    def test_empty(self):
        self.assertFalse(analyze({'length':0,'range':'bytes=-1'})['satisfiable'])
    def test_reversed(self):
        with self.assertRaises(ValueError): analyze({'length':100,'range':'bytes=9-2'})
    def test_multi(self):
        with self.assertRaises(ValueError): analyze({'length':100,'range':'bytes=1-2,4-5'})
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,encoding='utf-8',env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text(encoding='utf-8')))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
