import argparse

from . import ban_hyper_v, restore_hyper_v


def _confirm(action: str) -> bool:
    yn_inp = ""
    while yn_inp == "" or yn_inp[0] not in ["y", "n"]:
        yn_inp = input(f"Are you sure to {action} Hyper-V (y/N):").lower().strip()
    return yn_inp[0] == "y"


def main():
    parser = argparse.ArgumentParser(
        description="Disable or restore Hyper-V virtualization on Windows systems."
    )
    parser.add_argument(
        "--restore",
        action="store_true",
        help="restore the Hyper-V, VBS, Device Guard, and Credential Guard settings",
    )
    parser.add_argument(
        "--reboot",
        action="store_true",
        help="schedule a reboot after the PowerShell script finishes",
    )
    args = parser.parse_args()

    if args.restore:
        action = "restore"
        runner = restore_hyper_v
    else:
        action = "ban"
        runner = ban_hyper_v

    if not _confirm(action):
        print("Operation Abort.")
        return

    runner(args.reboot)


main()
