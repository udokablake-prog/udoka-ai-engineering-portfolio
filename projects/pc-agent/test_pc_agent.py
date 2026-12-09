import unittest
from pathlib import Path

import pc_agent


class IntentParsingTests(unittest.TestCase):
    def test_valid_action_is_parsed_and_trimmed(self):
        self.assertEqual(
            pc_agent.parse_ollama_action(
                '{"action":"search_files","query":"  invoice  "}'
            ),
            ("search_files", "invoice"),
        )

    def test_rejects_unknown_action(self):
        with self.assertRaises(ValueError):
            pc_agent.parse_ollama_action(
                '{"action":"run_shell","query":"whoami"}'
            )

    def test_rejects_non_string_query(self):
        with self.assertRaises(ValueError):
            pc_agent.parse_ollama_action('{"action":"open","query":12}')

    def test_rejects_json_array(self):
        with self.assertRaises(ValueError):
            pc_agent.parse_ollama_action('["open","calculator"]')


class SafetyRuleTests(unittest.TestCase):
    def test_critical_processes_are_protected(self):
        for name in ("lsass.exe", "powershell.exe", "ollama.exe",
                     "System Idle Process"):
            with self.subTest(name=name):
                self.assertTrue(pc_agent.is_protected_process(name))

    def test_process_protection_is_case_insensitive(self):
        self.assertTrue(pc_agent.is_protected_process("CSRSS.EXE"))

    def test_documents_are_allowed_from_search(self):
        self.assertTrue(pc_agent.is_safe_document_to_open(Path("notes.pdf")))
        self.assertTrue(pc_agent.is_safe_document_to_open(Path("readme.md")))

    def test_executables_and_scripts_are_blocked(self):
        for name in ("installer.exe", "script.ps1", "batch.bat",
                     "shortcut.lnk", "setup.msi"):
            with self.subTest(name=name):
                self.assertFalse(pc_agent.is_safe_document_to_open(Path(name)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
