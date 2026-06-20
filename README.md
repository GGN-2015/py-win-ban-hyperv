# py-win-ban-hyperv

Used to disable Hyper-V virtualization on Windows systems.

## Installation

```powershell
pip install py-win-ban-hyperv
```

## Usage

CLI:

```powershell
# you need to reboot after running this script
python -m py_win_ban_hyperv

# schedule a reboot for you after done (in 30s)
python -m py_win_ban_hyperv --reboot
```

Python Code:
```python
from py_win_ban_hyperv import ban_hyper_v
ban_hyper_v(reboot=False) # or, reboot=True
```
