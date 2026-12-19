"""Unit tests for the CS353 Group 06 assessment backend helpers.

Run from the frontend_out folder:
    python -m unittest discover -s tests -v
No network access is used: only the pure helper functions are tested.
"""
import sys
import unittest
from pathlib import Path

# Make src/server.py importable without installing anything.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import server  # noqa: E402


class TestValidateTargetIp(unittest.TestCase):
    def test_accepts_private_and_loopback(self):
        for ip in ("192.168.1.1", "10.0.0.5", "172.16.0.1", "127.0.0.1"):
            ok, result = server.validate_target_ip(ip)
            self.assertTrue(ok, f"{ip} should be accepted: {result}")
            self.assertEqual(result, ip)

    def test_rejects_public_ips(self):
        for ip in ("8.8.8.8", "1.1.1.1", "203.0.113.10"):
            ok, message = server.validate_target_ip(ip)
            self.assertFalse(ok, f"{ip} should be rejected")
            self.assertIn("private", message.lower())

    def test_rejects_hostnames_empty_and_malformed(self):
        for bad in ("router.local", "example.com", "", "   ", None,
                    "192.168.1.999", "192.168.1", "not-an-ip", "192.168.1.1/24"):
            ok, _ = server.validate_target_ip(bad)
            self.assertFalse(ok, f"{bad!r} should be rejected")


class TestAuthorization(unittest.TestCase):
    def test_true_is_accepted(self):
        ok, _ = server.check_authorization({"ip": "192.168.1.1", "authorized": True})
        self.assertTrue(ok)

    def test_missing_false_and_wrong_types_rejected(self):
        for payload in ({"ip": "192.168.1.1"},
                        {"ip": "192.168.1.1", "authorized": False},
                        {"ip": "192.168.1.1", "authorized": "true"},
                        {"ip": "192.168.1.1", "authorized": 1},
                        {}, None, "yes"):
            ok, message = server.check_authorization(payload)
            self.assertFalse(ok, f"{payload!r} should be rejected")
            self.assertIn("Authorization", message)


class TestRiskScoring(unittest.TestCase):
    def test_telnet_scores_worse_than_https_only(self):
        telnet = server.compute_risk([23])
        https_only = server.compute_risk([443])
        self.assertGreater(telnet["score"], https_only["score"])
        self.assertEqual(telnet["label"], "Medium")   # 50 points
        self.assertEqual(https_only["score"], 0)       # -15 clamped to 0
        self.assertEqual(https_only["label"], "Minimal")

    def test_http_open_scores_and_redirect_scores_less(self):
        plain_http = server.compute_risk([80], {"redirects_to_https": False})
        redirect = server.compute_risk([80, 443], {"redirects_to_https": True})
        self.assertEqual(plain_http["score"], 35)
        self.assertEqual(plain_http["label"], "Medium")
        self.assertLess(redirect["score"], plain_http["score"])

    def test_worst_case_is_high_and_clamped(self):
        worst = server.compute_risk([23, 80, 22], {"redirects_to_https": False})
        self.assertLessEqual(worst["score"], 100)
        self.assertEqual(worst["label"], "High")

    def test_http_open_finding_present(self):
        findings = server.build_findings([80], {"redirects_to_https": False}, None)
        titles = " ".join(f["title"].lower() for f in findings)
        self.assertIn("unencrypted management", titles)
        severities = {f["severity"] for f in findings}
        self.assertIn("high", severities)

    def test_telnet_and_no_management_findings(self):
        telnet = server.build_findings([23], None, None)
        self.assertTrue(any(f["severity"] == "high" and "telnet" in f["title"].lower()
                            for f in telnet))
        none_open = server.build_findings([], None, None)
        self.assertTrue(any("no management ports" in f["title"].lower()
                            for f in none_open))


class TestPassphraseEntropy(unittest.TestCase):
    def test_longer_and_more_classes_is_higher(self):
        weak = server.estimate_passphrase_entropy("password")
        stronger = server.estimate_passphrase_entropy("Password123!")
        longest = server.estimate_passphrase_entropy("River!Lantern-42-Quiet")
        self.assertLess(weak["bits"], stronger["bits"])
        self.assertLess(stronger["bits"], longest["bits"])

    def test_known_value(self):
        # "abc": lowercase only, charset 26, 3 * log2(26) = 14.1 bits.
        result = server.estimate_passphrase_entropy("abc")
        self.assertEqual(result["charset_size"], 26)
        self.assertEqual(result["classes"], ["lowercase"])
        self.assertAlmostEqual(result["bits"], 14.1, places=1)

    def test_empty_passphrase(self):
        result = server.estimate_passphrase_entropy("")
        self.assertEqual(result["bits"], 0.0)
        self.assertEqual(result["charset_size"], 0)


class TestSampleCsv(unittest.TestCase):
    def test_sample_csv_structure(self):
        sample = (Path(__file__).resolve().parent.parent
                  / "data" / "sample_wireshark_export.csv")
        result = server.parse_wireshark_csv(sample.read_text(encoding="utf-8"))
        self.assertGreaterEqual(result["total"], 50)
        self.assertLessEqual(result["total"], 80)
        # Protocol counts must add up to the total row count.
        self.assertEqual(sum(result["protocols"].values()), result["total"])
        for proto in ("DNS", "TCP", "HTTP", "ARP"):
            self.assertIn(proto, result["protocols"])
        self.assertTrue(result["top_talkers"])
        # Synthetic data only: every top talker is a private address.
        for talker in result["top_talkers"]:
            ok, _ = server.validate_target_ip(talker["address"])
            self.assertTrue(ok, f"non-private address in sample: {talker['address']}")

    def test_malformed_csv_raises_clear_error(self):
        with self.assertRaises(ValueError):
            server.parse_wireshark_csv("hello,world\n1,2\n")
        with self.assertRaises(ValueError):
            server.parse_wireshark_csv("")


if __name__ == "__main__":
    unittest.main()
