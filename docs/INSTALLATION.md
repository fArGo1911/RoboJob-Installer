# Installing and updating RoboJob on Windows

RoboJob is a private desktop job-search application. There is no RoboJob account or subscription. The official download and support repository is [RoboJob-Installer](https://github.com/fArGo1911/RoboJob-Installer). The application and paid-search service are maintained separately. The public download repository contains the installer, documentation and release information; the application source is private.

## Before installing

- Windows 10 or 11, 64-bit x64. Internet access is needed for setup downloads and searches. Reserve about 3 GB of free storage for the initial ZIP setup; job history, backups and optional local AI models require additional space.
- Obtain the ZIP from [GitHub Releases](https://github.com/fArGo1911/RoboJob-Installer/releases/latest). If a Windows Setup.exe is listed for that release, you may use it instead. The release page identifies the version and available files.
- RoboJob's current Windows installer is unsigned. Windows may show an unknown-publisher or reputation warning. Check the source and file hash before proceeding. If anything is unexpected, stop and ask through the official support repository. A checksum confirms the downloaded bytes match a published receipt; digital publisher signing is a separate protection.

### Verify your download

The public repository publishes a [release receipt](../release.json) containing the version, installer filename, source revision and SHA-256 checksum. Use the receipt for the exact release and filename you downloaded. For the latest ZIP, open PowerShell in your Downloads folder and run:

```powershell
$release = Invoke-RestMethod 'https://raw.githubusercontent.com/fArGo1911/RoboJob-Installer/main/release.json'
$release.version
$release.installer.name
$actual = (Get-FileHash -LiteralPath $release.installer.name -Algorithm SHA256).Hash
$actual -eq $release.installer.sha256
```

A result of `True` means the file matches the receipt. If you downloaded a different version or installer format, use the matching release checksum. For the graphical installer, use the separate `setup-release.json` receipt attached to the same release. If the hashes differ, download again from the official release page before running anything.

## What the installer does

1. Extract the entire ZIP into a folder, then double-click `Install.bat`. Setup.exe, when offered, has its own graphical wizard.
2. The ZIP welcome screen shows what setup downloads, estimated sizes and the program and data folders. Choose where to install and confirm before downloading. The graphical wizard asks for agreement to the licence and your chosen installation folder.
3. Setup checks Windows, Python and disk space, installs the program's dependencies in its own Python environment, and validates the installed program. Native releases use x64 Python 3.12. The earlier source release also accepts compatible Python 3.13 installations.
4. The optional local job-title model is downloaded and prepared. If that optional step fails, standard job matching remains available, and Settings > Health check can help you retry.
5. Setup creates the RoboJob shortcut on your desktop and Start menu. Graphical Setup uses named Windows on-demand tasks (`JobFinderInstallParts` and, when you select Open RoboJob, `JobFinderOpen`) to run its setup helper and start the application from the Windows user session. These tasks have no automatic time trigger. The parts task is removed after setup; the open task is removed by Windows Apps removal. Scheduled job searches are separately configured by you in the application. Open the shortcut to start your first-run wizard. In a compiled release the program's proprietary code is delivered as native Windows Python extensions; launchers, worker scripts and interface resources are included where required.

| Component | Approximate size | Source and purpose |
| --- | ---: | --- |
| Python 3.12, if needed | 30 MB for the ZIP's Python installer | [python.org](https://www.python.org/downloads/), or the Setup.exe [uv](https://docs.astral.sh/uv/guides/install-python/) helper, downloaded from its official publisher and verified when needed, which downloads [Python Build Standalone](https://docs.astral.sh/python-build-standalone/) from Astral on GitHub |
| Program dependencies | 60 MB for the ZIP's primary downloads | [PyPI](https://pypi.org/), packages listed in `requirements.txt`; the graphical installer uses its shipped dependency lock |
| Job title model | 1.1 GB | [TechWolf JobBERT-v3 on Hugging Face](https://huggingface.co/TechWolf/JobBERT-v3), for matching titles locally |
| Title model dependencies | About 230 MB; varies with the Python environment | [PyPI](https://pypi.org/), local model inference libraries |
| Microsoft Visual C++ x64 runtime, if needed | Approximately 19 MB at the time of testing | [Official Microsoft runtime download](https://aka.ms/vc14/vc_redist.x64.exe); Windows can require administrator approval |

Sizes are estimates. Existing compatible software and cached files reduce downloads. When the graphical installer is offered, the verified official setup helper is about 19 MB and is downloaded only if needed. The ZIP continues to use Python and PyPI directly. Local generative AI is a separate optional setup and can require several gigabytes more. RoboJob installs for your Windows user and does not require administrator rights for the core application; the separate Microsoft system runtime may need them.

## Your files, privacy and connections

- The ZIP's default program folder is `%LOCALAPPDATA%\Programs\Job Finder`. A new graphical Setup.exe installation defaults to `%LOCALAPPDATA%\Programs\JobFinder`. Setup.exe can retain the previous installation folder during an upgrade. You can choose a different folder in setup. Your private profile is kept separately under `%LOCALAPPDATA%\JobFinder`.
- A local browser page opens from the shortcut; the application uses the local computer rather than a hosted RoboJob account. A standard search sends search words and places to the job sites selected for that search. RoboJob uses the internet to download dependencies and models, check releases, and perform connections you choose.
- CVs and application history stay in the local profile. Optional cloud AI can receive relevant CV excerpts only with your explicit consent. Paid searches use your own Apify account and require your approval or separately authorized limits. Email assistance is optional and read-only; the application does not send your CV or application for you.
- Credentials you supply to RoboJob are stored through Windows credential storage where supported. Third-party plugins are optional and have their own permissions; read the [plugin safety guidance](DEVELOPERS.md#plugin-safety) before enabling one.
- The application has no RoboJob account and sends no usage telemetry. The optional update check uses the public GitHub release information. You can examine connection activity through the application's privacy and health controls.

## Updates, removal and help

- Quit RoboJob, download the latest installer from the official repository and run it. Setup checks existing installations and keeps the separate profile. You can also use Menu > About > Check for updates. Back up your profile from Settings > Your data before major changes.
- Windows Apps removal for Setup.exe removes the installed program and its own shortcuts. The ZIP Remove script removes its Python environment and shortcuts, then identifies whether the remaining program folder can be safely deleted. Your CV, saved jobs, application history and local profile remain. Removing those files is a separate deliberate action in Settings > Your data.
- If setup stops, the installer displays the failing step and keeps diagnostic details in `install-log.txt` (ZIP) or `install-parts.log` (Setup.exe) inside the program folder. Use Settings > Health check for missing optional components. If you need help, [open an issue](https://github.com/fArGo1911/RoboJob-Installer/issues). Issues and attachments are public; remove personal details, CV text and credentials from any log before sharing it.

## Licence and acknowledgements

The licence shipped with the specific release applies to that release. The RoboJob 1.2.1 distribution uses the [PolyForm Strict License 1.0.0](../LICENSE) for first-party application code. The package includes `THIRD-PARTY-LICENSES.md` and separate required notices for supplied third-party components and data. Dependencies and locally downloaded models retain their own licences. See the [developer documentation](DEVELOPERS.md) for plugin and paid-search integration.
