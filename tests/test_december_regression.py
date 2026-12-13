import unittest
from temporal_leakage_split import run

class DecemberRegression(unittest.TestCase):
    def test_string_can_never_be_read_as_pair_of_one_letter_ids(self):
        rows=[dict(id='a',time=0,available_at=0,label_available_at=0),
              dict(id='b',time=1,available_at=1,label_available_at=1)]
        with self.assertRaisesRegex(ValueError,'Invalid link'):
            run({'rows':rows,'cut':1,'links':['ab']})
        result=run({'rows':rows,'cut':1,'links':[['a','b']]})
        self.assertIn('lineage_crosses_split',result['purged'][0]['reasons'])
