# Llama.cpp add-on for Omni-Neo

Installer only. It does not ship llama.cpp or any GGUF.

Public repo: https://github.com/tattooinmtl/llama-addon-omni-neo

The Windows installer is the `v0.1.0` release asset `llama_addon_omni_neo.exe`. The Omni-Neo site serves the same file from its add-ons section.

`llama_addon_omni_neo.exe --install` writes:

- `%USERPROFILE%\.omni-neo\llama\pathsModels.txt` (only if you do not already have one)
- `%USERPROFILE%\.omni-neo\skills\llama\SKILL.md`

Then in Omni-Neo open the provider menu and choose **Llama config**. That window is where you:

- add or remove GGUF folders
- keep a separate server for Dory, Qwen 3.5, Spark 2.6, or any other model
- point each server at its own folder of `llama-server.exe`
- edit the bat that starts that server
- start and stop the server

Build the installer from this folder:

```
powershell -ExecutionPolicy Bypass -File .\build_exe.ps1
```

From the Omni-Neo repo the same script is `addons\llama\build_exe.ps1`. The output is `dist\llama_addon_omni_neo.exe`. That folder is not part of the git history.
