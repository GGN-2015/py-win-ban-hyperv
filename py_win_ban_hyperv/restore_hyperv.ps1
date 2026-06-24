echo "+================================================+"
echo "+          py-win-ban-hyperv: v0.2.0             +"
echo "+================================================+"
echo ""

Set-Location -LiteralPath $PSScriptRoot

echo "Restoring the Windows hypervisor launch at boot for the current boot entry."
bcdedit /set "{current}" hypervisorlaunchtype auto
echo ""

echo "Enabling Virtualization-Based Security in Device Guard settings."
reg add "HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard" /v EnableVirtualizationBasedSecurity /t REG_DWORD /d 1 /f
echo ""

echo "Enabling required platform security features for Device Guard."
reg add "HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard" /v RequirePlatformSecurityFeatures /t REG_DWORD /d 1 /f
echo ""

echo "Enabling Hypervisor-Enforced Code Integrity."
reg add "HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity" /v Enabled /t REG_DWORD /d 1 /f
reg add "HKLM\SYSTEM\CurrentControlSet\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity" /v Locked /t REG_DWORD /d 0 /f
echo ""

echo "Enabling Credential Guard through the LSA configuration flag."
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Lsa" /v LsaCfgFlags /t REG_DWORD /d 2 /f
echo ""

echo "Enabling all Microsoft Hyper-V optional features."
dism /online /enable-feature /featurename:Microsoft-Hyper-V-All /all /norestart
echo ""

echo "Enabling the Virtual Machine Platform optional feature."
dism /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
echo ""

echo "Enabling the Windows Hypervisor Platform optional feature."
dism /online /enable-feature /featurename:HypervisorPlatform /all /norestart
echo ""

echo "Enabling the Windows Sandbox optional feature."
dism /online /enable-feature /featurename:Containers-DisposableClientVM /all /norestart
echo ""

echo "Allowing scripts to run in this PowerShell process only."
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
echo ""

echo "Running the Device Guard and Credential Guard readiness tool to enable DG/CG."
& .\dgreadiness_v3.6\DG_Readiness_Tool_v3.6.ps1 -Enable
echo ""

echo "Done. Please reboot to validate the settings."
if ($args[0] -eq "True") {
    shutdown -r -t 30
}
pause
