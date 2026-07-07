import unittest
from src.csv_to_ansible import convert_csv_to_ansible

class TestCsvToAnsible(unittest.TestCase):

    def test_convert_csv_to_host_vars(self):
        csv_input = "hostname,var1,var2\nhost1,value1,value2\nhost2,value3,value4"
        expected_output = {
            'host1': {'var1': 'value1', 'var2': 'value2'},
            'host2': {'var1': 'value3', 'var2': 'value4'}
        }
        result = convert_csv_to_ansible(csv_input)
        self.assertEqual(result, expected_output)

    def test_empty_csv(self):
        csv_input = ""
        expected_output = {}
        result = convert_csv_to_ansible(csv_input)
        self.assertEqual(result, expected_output)

    def test_invalid_csv(self):
        csv_input = "hostname,var1,var2\nhost1,value1,value2\nhost2"
        with self.assertRaises(ValueError):
            convert_csv_to_ansible(csv_input)

if __name__ == '__main__':
    unittest.main()