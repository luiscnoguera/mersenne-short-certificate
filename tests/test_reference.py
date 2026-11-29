from pathlib import Path
import sys, unittest, random, json, tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from reference import parameters,step,verify,load
class ExactTests(unittest.TestCase):
    def test_folding(self):
        rng=random.Random(2026)
        for p in (5,7,9,11,13,31,127,521,3217):
            n=parameters(p,p//3+1)
            for x in (0,1,2,n-1,*[rng.randrange(int(n)) for _ in range(100)]):
                self.assertEqual(step(x,p,n),(x*x-2)%n)
    def test_invalid(self):
        for p,j in ((4,2),(11,3),(17,100),(True,2)):
            with self.assertRaises(ValueError): parameters(p,j)
        for c in (-1,31):
            with self.assertRaises(ValueError): verify(5,2,c)
    def test_known_file_metadata(self):
        p,j,n,c,h=load(Path(__file__).resolve().parents[1]/'data/certificado_M756839.json')
        self.assertEqual((p,j),(756839,252280))
        self.assertEqual(h,'5b1331bd455bbfd96a2750fcebbb533bb7555b38ac708abe7af38149fc0bf080')
        self.assertTrue(0<=c<n)
if __name__=='__main__': unittest.main()
