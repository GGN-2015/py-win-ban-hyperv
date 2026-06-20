import py_admin_launch
import os
DIRNOW = os.path.dirname(os.path.abspath(__file__))
BAN_HYPERV_PS1 = os.path.join(DIRNOW, "ban_hyperv.ps1")

def ban_hyper_v(reboot:bool):
    py_admin_launch.launch(["powershell", BAN_HYPERV_PS1, str(reboot)], cwd=DIRNOW)

if __name__ == "__main__":
    ban_hyper_v(True)
