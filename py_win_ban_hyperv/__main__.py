from . import ban_hyper_v
import sys

def main():
    yn_inp = ""
    while yn_inp == "" or yn_inp[0] not in ["y", "n"]:
        yn_inp = input("Are you sure to ban hyperV (y/N):").lower().strip()
    
    if yn_inp[0] == "y":
        reboot = "--reboot" in sys.argv
        ban_hyper_v(reboot)
    else:
        print("Operation Abort.")

main()
