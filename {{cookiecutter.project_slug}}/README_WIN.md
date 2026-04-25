# Local Environment Setup for Windows 10

## Prerequisites

### 1. Make

1. Install [Chocolatey](https://chocolatey.org/install)
2. Run `choco install make`

### 2. WSL2

Quick setup:
1. Run `dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart`
2. Run `dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart`
3. Install https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi
4. Run `wsl --set-default-version 2`

Known issues:
1. `Feature name VirtualMachinePlatform is unknown`. Please update your Windows 10 using [Update Assistant](https://www.microsoft.com/en-us/software-download/windows10) tool. This may take a while.
2. Update Assistant takes a few hours to run and then stucks. Double check `C:\$Windows.~BT\Sources\panther\setupact.log` log file tail. In case `Conexant ISST` driver is mentioned there, please update the audio driver: `https://support.hp.com/us-en/drivers/selfservice/hp-elitebook-840-g4-notebook-pc/11122291` and restart Update Assistant.

Links:
- https://docs.microsoft.com/en-us/windows/wsl/install-win10
- https://docs.docker.com/docker-for-windows/wsl/
- https://docs.microsoft.com/en-us/answers/questions/292086/upgrade-to-windows-10-2004-feature-update-issues-d.html
- https://superuser.com/questions/1635658/windows-10-upgrade-is-stuck-at-31
- https://answers.microsoft.com/en-us/windows/forum/all/updating-to-windows-10-version-2004conexant/c98ac1c5-0ddb-4964-b50d-9b3720ac7122

### 3. Docker

https://docs.docker.com/docker-for-windows/install/
