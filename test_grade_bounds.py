import unittest
from fractions import Fraction as F
from grade_bounds import course_bounds, classify
class BoundsTest(unittest.TestCase):
 def test_hidden_threshold(self):
  b=course_bounds('79.95','80.05','25','100')
  self.assertEqual(b,(F('84.9625'),F('85.0375')))
  self.assertIn('depends',classify(b,'85'))
  self.assertTrue(classify(b,'84.9').startswith('all'))
  self.assertTrue(classify(b,'85.1').startswith('no value'))
 def test_encloses_direct_projections(self):
  for w in range(101):
   lo,hi=course_bounds('79.95','80.05',str(w),'90')
   for c in [F('79.95'),F(80),F('80.05')]:
    exact=((100-w)*c+w*90)/100
    self.assertLessEqual(lo,exact);self.assertLessEqual(exact,hi)
   self.assertEqual(hi-lo,F('0.1')*(1-F(w,100)))
 def test_invalid(self):
  for args in [('81','80','25','100'),('-1','80','25','100'),('80','80','101','100'),('80','80','25','101')]:
   with self.assertRaises(ValueError):course_bounds(*args)
if __name__=='__main__':unittest.main()
