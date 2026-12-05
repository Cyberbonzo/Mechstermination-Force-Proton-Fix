# Mechstermination Force startup fix for Proton

If Steam Gaming Mode stays on its loading logo or shows a black screen while **Mechstermination Force** is running, this launcher fixes a hidden game window. Tested on an ASUS ROG Ally running Bazzite with **Proton Experimental**, Steam App ID `1257310`, build `5104592`.

## Install

1. Install Mechstermination Force through Steam. On the Linux device, open a terminal and run:

   ```sh
   mkdir -p "$HOME/.local/share"
   git clone https://github.com/Cyberbonzo/Mechstermination-Force-Proton-Fix.git "$HOME/.local/share/mechstermination-force-ally"
   ```

   If you already installed the standalone `launch.py` in that folder, you can keep using it. The script uses Python 3 and its standard library.

2. Open the game's Steam **Properties → Compatibility** and select **Proton Experimental**.
3. Under **Properties → General → Launch Options**, first copy your current options somewhere so you can restore them later. Then enter this single line:

   ```sh
   WINEDLLOVERRIDES="d3dcompiler_43=n,b;d3dcompiler_47=n,b" python3 "$HOME/.local/share/mechstermination-force-ally/launch.py" %command%
   ```

4. Start the game from Steam. On the tested build, the title screen appears and **A** opens character selection.

The tested installation already had native `d3dcompiler_43.dll` and `d3dcompiler_47.dll` in the game directory. The launch options preserve that setup. The DLL overrides alone still produced the loading-screen issue. A fresh Proton prefix without those DLLs has not been tested. A shader compilation error is a separate reported issue. [Valve Proton issue #9143](https://github.com/ValveSoftware/Proton/issues/9143)

## What the launcher changes

The game successfully creates its window with `CreateWindowExW`, then uses `GetLastError()` to decide whether to show it. A stale nonzero error can make the game skip `ShowWindow()` and the calls that bring the window to the foreground. The fix checks the returned window handle directly. [Microsoft's CreateWindowExW return-value documentation](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-createwindowexw#return-value)

At launch, the script checks the original `skrotd3d.exe` against SHA-256 `befc422689b891945bfd451f15390a4dae295c088eeaab24eed6307fa655095d` and checks the expected ten bytes at file offset `0xAA4B7`. For a match, it creates `skrotd3d-ally.exe` beside the original and passes that copy to Proton. For a different build, it launches the original executable. The game directory must be writable by your Steam user.

## Test results

The title screen, character selection and first playable stage worked on the Ally. Some gray blocks remained near the top of the image. Later stages were not tested.

## Uninstall

Restore the game's previous Steam launch options. You can then delete `skrotd3d-ally.exe` from the game directory and remove the launcher folder. Your Steam executable and save files remain intact.
