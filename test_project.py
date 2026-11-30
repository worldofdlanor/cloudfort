import json, unittest
from pathlib import Path
from policy import violations

class GuardrailTests(unittest.TestCase):
    def test_baseline(self):
        self.assertEqual(violations(json.loads(Path("main.tf.json").read_text())), [])
    def test_public_subnet(self):
        self.assertTrue(violations({"resource":{"aws_subnet":{"a":{"map_public_ip_on_launch":True}}}}))
    def test_open_ingress(self):
        self.assertTrue(violations({"resource":{"aws_security_group":{"a":{"ingress":[{"cidr_blocks":["0.0.0.0/0"]}]}}}}))
    def test_gateway(self):
        self.assertTrue(violations({"resource":{"aws_internet_gateway":{"a":{}}}}))
