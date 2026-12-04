import unittest
from agent import run_agent
class Core(unittest.TestCase):
    def test_sample(self):
        r=run_agent('Python, SQL, HTML, CSS, Machine Learning, Data Structures','Software Engineer',30,2)
        self.assertEqual(r['score'],37.5); self.assertEqual(len(r['missing']),5); self.assertEqual(sum(p['hours'] for p in r['plan']),60)
    def test_adapt(self):
        r=run_agent('Python, SQL','Software Engineer',20,2,completed=['Git']); self.assertNotIn('Git',[p['skill'] for p in r['plan']]); self.assertEqual(sum(p['hours'] for p in r['plan']),40)
    def test_ai(self):
        import sys,types
        from unittest.mock import patch
        class Client:
            def __init__(self,**kw):pass
            def chat(self,**kw):return types.SimpleNamespace(message=types.SimpleNamespace(content='{"order":["Git","Java","SQL","Data Structures","Algorithms","OOP","Problem Solving"],"advice":"Build a CLI app"}'))
        with patch.dict(sys.modules,{'ollama':types.SimpleNamespace(Client=Client)}):
            r=run_agent('Python','Software Engineer',30,2,True); self.assertEqual(r['mode'],'Local AI planning'); self.assertEqual(r['plan'][0]['skill'],'Git')
if __name__=='__main__':unittest.main()
