import os
import py_admin_launch

DIRNOW = os.path.dirname(os.path.abspath(__file__))
BAN_HYPERV_PS1 = os.path.join(DIRNOW, "ban_hyperv.ps1")
RESTORE_HYPERV_PS1 = os.path.join(DIRNOW, "restore_hyperv.ps1")


def _run_powershell_script(script_path: str, reboot: bool):
    py_admin_launch.launch(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            script_path,
            str(reboot),
        ],
        cwd=DIRNOW,
    )


def ban_hyper_v(reboot: bool):
    _run_powershell_script(BAN_HYPERV_PS1, reboot)


def restore_hyper_v(reboot: bool):
    _run_powershell_script(RESTORE_HYPERV_PS1, reboot)


if __name__ == "__main__":
    ban_hyper_v(True)
