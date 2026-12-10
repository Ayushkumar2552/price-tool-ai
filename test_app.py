import unittest
from types import SimpleNamespace as NS
from unittest.mock import Mock
from app import ask, get_product_price

class Tests(unittest.TestCase):
    def test_lookup(self):
        self.assertEqual(get_product_price(' Keyboard ')['price'], 1499)
    def test_missing(self):
        self.assertIn('error', get_product_price('unknown'))
    def test_loop(self):
        call = NS(type='function_call', name='get_product_price', arguments='{"product_name":"mouse"}', call_id='demo_call')
        client = Mock()
        client.responses.create.side_effect = [NS(output=[call]), NS(output=[], output_text='The mouse costs ₹599.')]
        self.assertEqual(ask(client, 'How much is a mouse?'), 'The mouse costs ₹599.')
        output = client.responses.create.call_args.kwargs['input'][-1]
        self.assertEqual(output['call_id'], 'demo_call')
        self.assertIn('599', output['output'])
    def test_no_call(self):
        client = Mock()
        client.responses.create.return_value = NS(output=[], output_text='Hello')
        self.assertEqual(ask(client, 'Hello'), 'Hello')

if __name__ == '__main__':
    unittest.main()
