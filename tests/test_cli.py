import contextlib
import io
import unittest
from unittest import mock

from py_win_ban_hyperv import __main__ as cli


class MainTests(unittest.TestCase):
    def test_yes_skips_confirmation_and_bans_hyper_v(self) -> None:
        with (
            mock.patch.object(cli, "_confirm") as confirm,
            mock.patch.object(cli, "ban_hyper_v") as ban,
        ):
            cli.main(["--yes"])

        confirm.assert_not_called()
        ban.assert_called_once_with(False)

    def test_yes_preserves_restore_and_reboot_options(self) -> None:
        with (
            mock.patch.object(cli, "_confirm") as confirm,
            mock.patch.object(cli, "restore_hyper_v") as restore,
        ):
            cli.main(["--restore", "--reboot", "--yes"])

        confirm.assert_not_called()
        restore.assert_called_once_with(True)

    def test_rejected_confirmation_aborts_operation(self) -> None:
        output = io.StringIO()
        with (
            mock.patch.object(cli, "_confirm", return_value=False) as confirm,
            mock.patch.object(cli, "ban_hyper_v") as ban,
            contextlib.redirect_stdout(output),
        ):
            cli.main([])

        confirm.assert_called_once_with("ban")
        ban.assert_not_called()
        self.assertEqual(output.getvalue().strip(), "Operation Abort.")


if __name__ == "__main__":
    unittest.main()
