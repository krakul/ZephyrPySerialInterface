# SPDX-License-Identifier: MIT

import unittest
from ZephyrPySerialInterface.ZephyrPySerialInterface import SerialRequest, CLIResponseMessage, DebugEventMessage, \
    InfoEventMessage, WarningEventMessage, ErrorEventMessage


class TestZephyrSerialRequest(unittest.TestCase):

    def test_parse_message_cli_response(self):
        event = SerialRequest.parse_message(b"OK\r\n")
        self.assertIsInstance(event, CLIResponseMessage)
        self.assertEqual(event.content, "OK")

    def test_parse_message_esp_error(self):
        event = SerialRequest.parse_message(b"E: Zephyr ERROR\r\n")
        self.assertIsInstance(event, ErrorEventMessage)
        self.assertEqual(event.content, "E: Zephyr ERROR")

    def test_parse_message_esp_warning(self):
        event = SerialRequest.parse_message(b"W: Zephyr WARNING\r\n")
        self.assertIsInstance(event, WarningEventMessage)
        self.assertEqual(event.content, "W: Zephyr WARNING")

    def test_parse_message_esp_info(self):
        event = SerialRequest.parse_message(b"I: Zephyr INFO\r\n")
        self.assertIsInstance(event, InfoEventMessage)
        self.assertEqual(event.content, "I: Zephyr INFO")

    def test_parse_message_esp_debug(self):
        event = SerialRequest.parse_message(b"D: Zephyr DEBUG\r\n")
        self.assertIsInstance(event, DebugEventMessage)
        self.assertEqual(event.content, "D: Zephyr DEBUG")

if __name__ == '__main__':
    unittest.main()
