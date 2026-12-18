import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

from NIDRA.nidra_gui import launcher


class GuiLauncherTests(unittest.TestCase):
    def test_missing_runtime_explains_how_to_prepare_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as temp, \
                patch.object(launcher, '__file__', str(Path(temp) / 'launcher.py')):
            with self.assertRaisesRegex(FileNotFoundError, 'python build_support.py'):
                launcher.neutralino_binary()

    def test_platform_and_frozen_resource_paths(self) -> None:
        cases = [
            ('win32', 'AMD64', 'neutralino-win_x64.exe'),
            ('darwin', 'x86_64', 'neutralino-mac_x64'),
            ('darwin', 'arm64', 'neutralino-mac_arm64'),
            ('linux', 'x86_64', 'neutralino-linux_x64'),
            ('linux', 'aarch64', 'neutralino-linux_arm64'),
            ('linux', 'armv7l', 'neutralino-linux_armhf'),
        ]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for frozen in (False, True):
                runtime = root / ('_internal' if frozen else '') / 'neutralino'
                (runtime / 'bin').mkdir(parents=True, exist_ok=True)
                for system, machine, name in cases:
                    with self.subTest(frozen=frozen, system=system, machine=machine):
                        binary = runtime / 'bin' / name
                        binary.touch()
                        with patch.object(launcher.sys, 'platform', system), \
                                patch.object(launcher.platform, 'machine', return_value=machine), \
                                patch.object(launcher, '__file__', str(root / 'launcher.py')):
                            if frozen:
                                with patch.object(launcher.sys, '_MEIPASS', str(runtime.parent), create=True):
                                    self.assertEqual(launcher.neutralino_binary(), binary)
                            else:
                                self.assertEqual(launcher.neutralino_binary(), binary)

    def test_runtime_failure_is_reported(self) -> None:
        process = Mock()
        process.wait.return_value = 1
        with patch.object(launcher, 'neutralino_binary', return_value=Path(__file__)), \
                patch.object(launcher.os, 'access', return_value=True), \
                patch.object(launcher.subprocess, 'Popen', return_value=process):
            with self.assertRaisesRegex(RuntimeError, 'status 1'):
                launcher.run_neutralino('http://127.0.0.1:5001')

    def test_interrupt_terminates_and_reaps_window(self) -> None:
        process = Mock()
        process.poll.return_value = None
        process.wait.side_effect = [KeyboardInterrupt, subprocess.TimeoutExpired('neutralino', 5), 0]
        with patch.object(launcher, 'neutralino_binary', return_value=Path(__file__)), \
                patch.object(launcher.os, 'access', return_value=True), \
                patch.object(launcher.subprocess, 'Popen', return_value=process):
            with self.assertRaises(KeyboardInterrupt):
                launcher.run_neutralino('http://127.0.0.1:5001')
        process.terminate.assert_called_once()
        process.kill.assert_called_once()
        self.assertEqual(process.wait.call_count, 3)

    def test_default_browser_headless_and_failed_launch_cleanup(self) -> None:
        cases = [({}, False, False), ({'NIDRA_BROWSER': '1'}, True, False),
                 ({'NIDRA_NO_BROWSER': '1', 'NIDRA_BROWSER': '1'}, False, True)]
        for env, browser, headless in cases:
            for fail in (False, True):
                with self.subTest(env=env, fail=fail), \
                        patch.dict(os.environ, {'NIDRA_PORT': '5001', **env}, clear=True), \
                        patch.object(launcher.multiprocessing, 'set_start_method'), \
                        patch('matplotlib.font_manager.FontManager'), \
                        patch.object(launcher, 'ServerWrapper') as server_class, \
                        patch.object(launcher, 'run_neutralino') as window, \
                        patch.object(launcher.webbrowser, 'open') as open_browser:
                    server = server_class.return_value
                    window.side_effect = RuntimeError('failed') if fail else None
                    server.join.side_effect = [KeyboardInterrupt, None] if browser or headless else None
                    if fail and not (browser or headless):
                        with self.assertRaisesRegex(RuntimeError, 'failed'):
                            launcher.main()
                    else:
                        launcher.main()
                    self.assertEqual(window.call_count, int(not browser and not headless))
                    self.assertEqual(open_browser.call_count, int(browser))
                    self.assertEqual(launcher.nidra_app.app.config['NIDRA_DESKTOP'], not browser and not headless)
                    server.shutdown.assert_called_once()
                    self.assertTrue(launcher.nidra_app.cancel_event.is_set())
        launcher.nidra_app.app.config.pop('NIDRA_DESKTOP', None)
        launcher.nidra_app.cancel_event.clear()

    def test_page_unload_and_register_cannot_stop_desktop_backend(self) -> None:
        app = launcher.nidra_app.app
        with patch.dict(app.config, {'NIDRA_DESKTOP': True}), \
                patch.object(launcher.nidra_app.threading, 'Thread') as thread:
            client = app.test_client()
            self.assertEqual(client.post('/goodbye').status_code, 200)
            self.assertEqual(client.post('/register', json={'url': 'http://127.0.0.1:5001'}).status_code, 200)
            self.assertEqual(client.get('/status').status_code, 200)
            thread.assert_not_called()


if __name__ == '__main__':
    unittest.main()
