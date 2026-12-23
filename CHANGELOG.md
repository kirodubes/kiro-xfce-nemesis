# Changelog

## 2026.12.23

### What Changed
- **Kiro's XFCE now has sounds.** New users hear a login sound, a sound on the volume keys, and a sound with
  notifications from apps that ask for one. They come from the ocean sound theme, which the Kiro ISO ships from now on;
  without it the standard freedesktop sounds play. Turn them off in Settings > Appearance > "Enable event sounds".
  Existing users keep their own settings, so nothing changes for them.

### Technical Details
- `xsettings.xml`: `EnableEventSounds` true, `SoundThemeName` ocean. libcanberra reads both through GTK, so that one
  switch also silences the login sound and the volume keys.
- The volume keys run `pamixer`, which bypasses the sound option of XFCE's volume plugin, so the shortcut itself calls
  `canberra-gtk-play -i audio-volume-change` after it. Mute stays silent.
- The login sound starts from `/etc/xdg/autostart` (XFCE only). `libcanberra` is now a dependency of the package.
  ocean-sound-theme is not, so users can remove it.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xsettings.xml`
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`
- `etc/xdg/autostart/kiro-xfce-login-sound.desktop` (new)
- `CLAUDE.md`

## 2026.12.20

### What Changed
- **XFCE users who installed earlier get screen sleep at 15 minutes** (once per user, only where the old default
  blank 15 + sleep 30 is still set). Mirrored from production kiro-xfce (same day); details and test there.
- **The print queue applet now ends with the XFCE session**, so the old login no longer stays "closing" with a
  stale xfconfd for the next login. Mirrored from production kiro-xfce (same day); details and test there.
- **Super+Ctrl+Shift+G opens the Gaming Tweak Tool.** The key runs `gaming-tweak-tool`; when the paid Premium is installed the same command opens Premium. It sits next to Super+Ctrl+S (kiro-keybindings) and is listed in the keybindings cheatsheet.

### Technical Details
- Same two files as production: a helper that waits for X to end (`xprop -root -spy`) and kills only the
  `applet.py` of its own session cgroup, started from `/etc/xdg/autostart` (XFCE only).
- Added in the same syntax as the existing `kiro-keybindings` (Super+Ctrl+S) binding, directly after it; no existing Super+Ctrl+Shift+G binding was present. Cheatsheet line: `super + ctrl + shift + g  gaming-tweak-tool (Steam, GameMode, game tweaks)`.

### Files Modified
- `usr/bin/kiro-xfce-dpms-sleep-15` (new)
- `etc/xdg/autostart/kiro-xfce-dpms-sleep-15.desktop` (new)
- `usr/bin/kiro-xfce-print-applet-logout` (new)
- `etc/xdg/autostart/kiro-xfce-print-applet-logout.desktop` (new)
- `etc/skel/.config/xfce4/keybindings.txt`, `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`

## 2026.12.13

### What Changed
- **Ctrl+Alt+H shows KiroTux XFCE Premium.** Without the app it opens an offline slideshow of it in the browser
  (every tab, then all 190 looks, with a Ko-fi button); with the app installed it opens the app. It used to open
  ohmychadwm-tweak-tool in XFCE. The same change is in production kiro-xfce (00fa5c1).

### Technical Details
- Mirrored by hand from production 00fa5c1: `usr/bin/kiro-xfce-premium-key`, the page in
  `usr/share/kiro-xfce/kirotux-xfce-premium/`, its generator `tools/make-premium-page.py` + `tools/premium-page.html`,
  the `<Primary><Alt>h` binding and the `keybindings.txt` line. See production's CHANGELOG for the details.
- The Ko-fi button opens in a new tab (mirror of production 2fdb1d8).
- The page is now a link list on top plus all 200 items to scroll (no slideshow), and the key shows a "No web
  browser found" notification when there is no browser (mirror of production 45a84e7).

### Files Modified
- `usr/bin/kiro-xfce-premium-key` (new), `usr/share/kiro-xfce/kirotux-xfce-premium/` (new), `tools/` (2 new)
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`,
  `etc/skel/.config/xfce4/keybindings.txt`, `CHANGELOG.md`

## 2026.12.11

### What Changed
- **The brightness keys work again.** They called `xbacklight`, which does nothing on the modesetting driver most
  laptops use today. They now call `brightnessctl`, like the tiling WM editions. The same change is in production kiro-xfce.

### Technical Details
- `xfce4-keyboard-shortcuts.xml`: `XF86MonBrightnessUp/Down` → `brightnessctl -c backlight set +10%` / `10%-`
  (`-c backlight` skips keyboard LEDs); `keybindings.txt` follows. xfce4-power-manager does not handle the keys
  (`handle-brightness-keys` unset), so they are not stepped twice. `brightnessctl` added to the recipe's `depends`.
  Existing users keep their own xfconf (skel is copied once): only new users and fresh installs get the new keys.
- Added to the "Keybinding overrides" list in CLAUDE.md so a VM-sync pass keeps it.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`
- `CLAUDE.md`

## 2026.12.05

### What Changed
- **Testing twin `kiro-xfce-nemesis` created** from production `bb03927` (Erik). Changes to the XFCE edition are
  tested here first; the package provides/conflicts `kiro-xfce`.
- **A user who existed before the XFCE edition was installed gets Kiro's XFCE config.** /etc/skel only reaches new
  users; such a user got plain Xfce (picard, 2026-12-05). New session "Kiro Xfce" creates a missing ~/.config/xfce4
  and ~/.config/Thunar from /etc/skel at login (never overwrites), then runs startxfce4. The upstream "Xfce Session"
  is hidden, like the Wayland one already was (Erik).

### Technical Details
- `usr/share/xsessions/kiro-xfce.desktop` → `usr/bin/kiro-xfce-session` (`kiro-seed-config`, guarded;
  `DESKTOP_SESSION=xfce` for Kiro's scripts; `exec startxfce4`). `kiro-xfce-hide-upstream-session` now hides
  xfce-wayland.desktop and xfce.desktop; the hook targets both; the recipe's .install runs it and un-hides
  xfce.desktop on removal. An autostart entry would be too late: xfconfd has read the settings by then.

### Files Modified
- `CLAUDE.md`, `README.md` (twin header and note)
- `usr/bin/kiro-xfce-session` (new), `usr/share/xsessions/kiro-xfce.desktop` (new), `usr/bin/kiro-xfce-hide-upstream-session`,
  `usr/share/libalpm/hooks/kiro-xfce-hide-upstream-session.hook`

## 2026.12.03

### What Changed
- **The desktop comes back after waking from sleep on NVIDIA.** On riker (RTX 2060, driver 620, three screens) the
  first suspend of an XFCE session woke up to three black screens with only the mouse cursor; keys did nothing, only
  opening a new window (Ctrl+Alt+T) brought the picture back. The cause is xfwm4's compositor, which draws nothing
  after that resume: with the compositor off the desktop came back fine. Rather than switching the compositor off
  (shadows and transparency gone for everyone), a small helper now wakes the compositor right after every wake, so
  the look stays the same. Found while testing the Kiro 26.12.03 ISO.

### Technical Details
- `usr/bin/kiro-xfce-resume-redraw` runs inside the session (started from `/etc/xdg/autostart`, XFCE only), listens
  to logind's `PrepareForSleep` signal with `gdbus monitor --system`, and on `false` (woke up) waits 2 s and runs
  `glxinfo -B` once. Starting any OpenGL client on the NVIDIA card makes the stuck compositor draw again (that is
  why Ctrl+Alt+T, Alacritty, helped); no window shows. It lives in `/etc/xdg`, so existing users get it on their
  next login too, not only new installs. `mesa-utils` (glxinfo) is now a dependency.
- **The first two versions (26.12-01, 26.12-02) ran `xfwm4 --replace` instead.** That passed after a logout/login
  but **failed after a fresh reboot** (round 11): the old xfwm4 never gave up its place, even ignored SIGTERM, and
  the new one gave up. A tiny transparent GTK window did not help either; `glxinfo -B` alone did (round 12).
- Plain `#!/bin/sh`, silent, always exits 0: it runs inside a login (listed in Kiro-HQ `TEMPLATE_EXCLUSIONS.md`).
- **It ends with the X session.** The first version (26.12-01) kept running after logout, because `gdbus monitor`
  never stops by itself. That kept the old login "closing" and its xfconfd alive, so the next login got stale
  settings: on picard, XFCE installed through ATT kept XFCE's stock look after a logout/login. Now `gdbus` writes
  into a fifo and `xprop -root -spy` watches X; when X goes away it kills `gdbus` and the helper exits (checked
  with Xvfb). `xprop` comes with at-spi2-core, so every GTK desktop has it.
- Ruled out on riker before this: NVIDIA's own sleep services (no effect: driver 620 open runs with
  `UseKernelSuspendNotifiers=1`, so `nvidia-sleep.sh` exits at once), xfwm4 `vblank_mode=xpresent`, X's and
  xfce4-screensaver's blanking, a console switch, `xfdesktop --reload`, restarting the panel, toggling the compositor.
- Tested on riker: rounds 1, 2, 6, 7 black; compositor off pass; `xfwm4 --replace` pass after logout/login
  (rounds 9, 10) but black after a reboot (round 11); `glxinfo -B` on a black screen brought it back (round 12).
  The glxinfo version (26.12-03) passed 3 of 3 rounds, each after a fresh reboot + login + suspend (full desktop on
  all three screens, xfwm4 not restarted).

### Files Modified
- `usr/bin/kiro-xfce-resume-redraw` (new)
- `etc/xdg/autostart/kiro-xfce-resume-redraw.desktop` (new)
- `CHANGELOG.md`

## 2026.11.27

### What Changed
- **Screens really switch off after 15 minutes**, on AC and on battery. The power manager blanked them after 15
  minutes but only put them to sleep after 30 (`dpms-on-ac-sleep`, `dpms-on-battery-sleep` 30 → 15). Blanking goes
  through the graphics driver; on riker (two screens on an RTX 2060, one on the motherboard HDMI) the screen on the
  other GPU never got it and stayed on, while DPMS sleep reached all three. ohmychadwm starts the same
  xfce4-power-manager, so both desktops get it. Turning off after 60 / 45 minutes is unchanged.
- **The Kiro wallpaper on a screen connected to a second GPU.** The desktop default lists a wallpaper per monitor
  name (about 70 names), but not `HDMI-1-1` / `HDMI-1-2`, the names X gives outputs of a second GPU (riker's BenQ on
  the motherboard HDMI next to an RTX 2060). That screen got XFCE's own wallpaper. Both names now have the same six
  workspaces with the Kiro wallpaper as `HDMI-1-0`. Later the same evening `HDMI-1-3` and `HDMI-1-4` too: DRM numbers
  HDMI connectors across all GPUs in driver load order, so once the NVIDIA driver loaded first (early KMS) riker's
  BenQ became `HDMI-A-3` → X's `HDMI-1-3`.

### Technical Details
- Only the shipped default in `/etc/skel` changes, so new installs get it. The Ohmychadwm Tweak Tool sets it once
  for existing users who still have the old 30 (blank 15, sleep 30); anyone with their own values keeps them.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-power-manager.xml`
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-desktop.xml` (two monitor blocks copied from `HDMI-1-0`)
- `CHANGELOG.md`

## 2026.11.07

### What Changed

- New Thunar right-click action "Paint with Kiro Atelier" on pictures. With Kiro Atelier installed it sends the
  selected pictures to it; without it, it opens a local page that shows every Kiro Atelier style on three photos,
  what a computer needs (NVIDIA RTX 20xx or newer, 6 GB video memory, 16 GB memory, ~20 GB disk, Arch-based), the
  free KA Check and a link to the Ko-fi page. Waited until the Ko-fi page was live.
- Thunar's right-click "Create symlink" action now shows a coloured icon like the other custom actions. Before, it was the only action with a symbolic icon, which GTK always draws flat in the menu's text colour.

### Technical Details

- `uca.xml`: `sh -c 'if command -v kiro-atelier …; then setsid -f kiro-atelier "$@"; else xdg-open /usr/share/kiro-xfce/kiro-atelier/index.html; fi' _ %F`, image files only, icon `applications-graphics` (exists in Surfn and Surfn-Kiro without Kiro Atelier). "Paint first" stays Kiro Atelier's own action. Only new users (or a skel reset) get it.
- The page (`usr/share/kiro-xfce/kiro-atelier/`, 4.3 MB, 43 JPEGs at 960 px) is generated by `tools/make-atelier-page.py` from the CC0 style gallery and template `tools/atelier-page.html`; `tools/` is not packaged. Fully offline: inline CSS/JS, only the Ko-fi link goes outside. Requirements mirror KA Check's thresholds. The portrait photo is left out (no model release), and so are the per-painting times (still an open question).
- Tested both branches of the command with stub binaries, `xmllint`, and the page in headless Chromium (light, dark, phone width).
- `uca.xml` icon `insert-link-symbolic` → `insert-link`. The other 25 actions already use regular icon names. neo-candy-icons got a new candy `insert-link` (chain + plus, blue `#5570FF → #4DD3FF`) the same day; Surfn already has a colourful one.
- Existing users keep their own `~/.config/Thunar/uca.xml`; only new users (or a skel reset) get the change.

### Files Modified

- README.md
- tools/make-atelier-page.py, tools/atelier-page.html (new)
- usr/share/kiro-xfce/kiro-atelier/ (new)
- etc/skel/.config/Thunar/uca.xml

## 2026.11.06

### What Changed
- **New XFCE users get Surfn Kiro as icon theme.**

### Technical Details
- `xsettings.xml` `IconThemeName` → Surfn-Kiro (skel).

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xsettings.xml`
- `CHANGELOG.md`

## 2026.11.05

### What Changed
- New Thunar right-click action "Set as wallpaper Variety" for images. When Variety is running it sets the picture
  through Variety, so Variety stays in sync: Alt+F (`variety -f`) favourites this picture and next/previous continue
  from it. This is the same approach as Kiro Atelier. When Variety is not running, a notification says so and
  offers a "Start Variety" button: clicking it starts Variety with the clicked picture as wallpaper.
- "Set as wallpaper SS" (the image on each monitor) and "DS" (one image spanned across all monitors) now go
  through Variety when it runs, so previous/next and Alt+F know the picture. Before, they called feh behind
  Variety's back. Without Variety they stay plain feh, and Variety takes that wallpaper over on its next start.
- DS showed a "?" icon: `com.deepin.ScreenShot` does not exist in Surfn (only `com.deepin.Screenshot`).
  DS now uses the same `kscreenshot` icon as SS.
- Tested in the Kiro VM, XFCE and ohmychadwm: set with Variety running (history + Alt+F favourite), button start,
  dismiss, SS/DS with and without Variety, previous/next, file names with spaces and accents.

### Technical Details
- Detection uses the same anchored pattern as Kiro Atelier (`^(\S*python[0-9.]* )?\S*/variety( |$)`), because
  Variety runs as `python3 /usr/bin/variety`. The `^` anchor also keeps it from matching the action's own `sh -c`.
- `notify-send --action=start="Start Variety" --wait -t 10000` prints `start` when the button is clicked; only then
  `setsid -f variety --set "$1"` runs. A cold `variety --set` first re-applies Variety's last wallpaper, then the
  clicked picture about 3 s later, so the desktop flickers once. Dismissed or expired: nothing starts.
- 10 s instead of xfce4-notifyd's 5 s default, so there is time to reach the button.
- SS with Variety: `variety --set` only, because Variety's `set_wallpaper_kiro` already runs `feh --bg-fill` in
  tiling WMs. DS with Variety: `variety --set`, `sleep 3`, then `feh --bg-fill --no-xinerama` on top to span it;
  Variety's own next/previous go back to per-monitor fill.

### Files Modified
- `etc/skel/.config/Thunar/uca.xml`

## 2026.11.03

### What Changed
- xfce4-power-manager no longer resets the power profile to "balanced" at every login. On AC it now asks
  for "performance", so the tuned pin that kiro_final sets (`ppd_base_profile = performance`,
  `throughput-performance`) holds. This covers XFCE and ohmychadwm, which also starts xfce4-power-manager.

### Technical Details
- xfce4-power-manager 4.20 sets the system profile through the power-profiles D-Bus API (served by tuned-ppd)
  from `profile-on-ac` / `profile-on-battery`. With `profile-on-ac` unset it requested "balanced", and tuned-ppd
  wrote that back to `/etc/tuned/ppd_base_profile`, so kiro-audit failed both tuned checks after a reboot.
- `profile-on-battery` is left at the default so laptops still save power on battery.
- Skel only: existing users get it from kiro-skell or a manual `xfconf-query`.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-power-manager.xml`

## 2026.10.25

### What Changed
- Ctrl+Alt+H opens the Ohmychadwm Tweak Tool here too (the successor of Ohmychadwm Appearance; on ohmychadwm it is
  the same key). Its Look page sets the theme, icons, cursor and font for XFCE as well, because they
  share the same GTK and xsettings. The keybindings cheatsheet lists it.

### Technical Details
- Plain command, like the other tweak-tool keys here: on an XFCE-only install without the tool the key does nothing.
  Ctrl+Alt+H was free in the Kiro shortcuts, XFCE's own defaults and a live config.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`

## 2026.10.19

### What Changed
- Added the new ohmychadwm keybindings (added to ohmychadwm today) so they work the same here:
  - Super+K shows keybindings
  - Super+Ctrl+L locks the screen
  - Super+Ctrl+A opens pavucontrol
  - Super+Ctrl+Shift+A opens an AI agent (`alacritty -e claude`); Claude Code is not part of Kiro, so without it the terminal closes straight away
  - Super+Shift+F opens thunar
  - Super+Shift+B opens vivaldi
  - Super+Shift+N opens code
  - Super+Shift+M opens spotify
  - XF86AudioMicMute mutes the microphone
  - Alt+volume keys change the volume by 1%

### Technical Details
- Propagated with `kiro-update-keybindings.py`, then checked by hand: the engine does not expand sxhkd `{h,j,k,l}` braces, i3 `$down`-style variables, or the WM-native configs, so it proposed some keys that were already taken.
- Super+W (close) and Super+Up/Down (focus) were not ported; they are window-manager actions, native per WM.
- `ctrl+alt+x` → `oma` was not ported: oma is ohmychadwm Appearance and only works there.
- The engine wanted to swap `Print` (xfce4-screenshooter) for scrot and Super+Shift+X (session logout) for edu-powermenu; both kept as they were.
- Added the new keys to the cheatsheet and bumped its Generated date.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`

## 2026.10.08

### What Changed
- **Note:** `etc/skel/.config/dconf/user` is not packaged — the PKGBUILD copies only `Thunar/`, `xfce4/`,
  `autostart/` and `usr/` — so the dconf edits below live in this repo only and reach no ISO. On a live ISO,
  xfsettingsd already syncs `gtk-theme` to `Arc-Dawn-Dark`; `color-scheme` stays `default`.
- The skel dconf setting `org.gnome.desktop.interface gtk-theme` is now `Arc-Dawn-Dark` instead of `Arc-Dark`, so it
  matches the GTK theme XFCE actually applies.
- The GNOME window-manager theme key (`org.gnome.desktop.wm.preferences theme`) follows suit: `Arc-Dark` →
  `Arc-Dawn-Dark`. xfwm4 doesn't read it; this is for consistency.
- Three wallpaper keys that pointed to a file in the developer's own home folder are removed
  (`org.gnome.desktop.background picture-uri` / `picture-uri-dark`, `org.gnome.desktop.screensaver picture-uri`).
  On a user's system they pointed to a file that doesn't exist; XFCE sets its wallpaper through xfconf, not these keys.

### Technical Details
- `etc/skel/.config/dconf/user` is a binary GVDB file. It was edited on a copy with `dconf write` inside a private
  `dbus-run-session` (`XDG_CONFIG_HOME` pointed at the copy), so the dconf service wrote the copy and not the live
  user database. `dconf dump` before/after differs only in these keys. The wallpaper keys were removed with
  `dconf reset`, so they fall back to the schema defaults; `strings` on the new file finds no trace of the old path.

### Files Modified
- etc/skel/.config/dconf/user

## 2026.10.04

### What Changed
- The Kiro wallpaper now also shows on monitors connected as `DP-0` and `DP-2`. On a desktop with an RTX 3070 and
  three monitors (nvidia driver: DP-2, HDMI-0, DP-0), only the HDMI-0 screen had the wallpaper; the other two were
  blank.

### Technical Details
- xfdesktop 4.20 reads `/backdrop/screen0/monitor<connector>/workspaceN`. The 2024 `DP-0` entry was added without
  the `monitor` prefix, so xfdesktop never read it, and there was no DP-2 entry at all. Added `monitorDP-0` and
  `monitorDP-2` as copies of the `monitorDP-1` block (workspaces 0–5, image-style 5, kiro-wallpaper.jpg).
- The old unprefixed `DP-0` / `DP-1` blocks are left in place; they're harmless.
- Then added 46 more `monitor<connector>` entries so the wallpaper is set whatever the GPU driver calls its
  outputs. Existing entries are left unchanged; nothing was removed.
  - Modesetting (Intel/AMD/nouveau): `eDP-1/2`, `HDMI-3/4`, `DP-3…6`, `DVI-I-2`, `DVI-D-2`.
  - Docks and MST hubs: `DP-1-1…DP-3-3`.
  - Reverse PRIME outputs on hybrid laptops: `HDMI-1-0`, `DP-1-0`, `DP-1-1-0`.
  - VMs: `Virtual-0/3/4`.
  - nvidia: `DP-7`, `DVI-I-0`.
  - xf86-video-amdgpu/ati: `eDP`, `LVDS`, `VGA-0`, `DVI-0`, `DisplayPort-0…5`, `HDMI-A-0…2`.
  - xf86-video-intel: `eDP1`, `VGA1`, `DP1…3`, `HDMI3`.
  - Each new entry covers workspaces 0–5, the same as `monitorDP-1`.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-desktop.xml`

## 2026.09.27

### What Changed
- Reworded the `keybindings.txt` header: dropped "DO NOT EDIT BY HAND" and the generator name, added a line telling users it lists the default bindings and they can edit it to match their own. A user changed a binding, expected the file to update itself, and went looking for a generator that isn't part of Kiro.

### Technical Details
- `Generated:` now carries only the date, so the kiro-keybindings HTML/PDF footer (which prints everything after `Generated:`) shows a clean date. The new line is a `#` comment, which both kiro-keybindings parsers skip. Bindings unchanged.

### Files Modified
- `etc/skel/.config/xfce4/keybindings.txt`

## 2026.06.30

### What Changed
- Removed the `update-system` keybinding (`Ctrl + Alt + Shift + F1` and `Ctrl + Super + Shift + F1`). `update-system` is a personal maintenance script that had slipped into ohmychadwm and propagated across every Kiro environment; it is not part of the shipped desktop, so the binding is gone. The cheatsheet `keybindings.txt` was updated to match.
- Deleted the generated `keybindings.html` / `keybindings.pdf` cheatsheets — these will be regenerated by a different process.
- Reverted the `Print` key back to `xfce4-screenshooter -f` (it had been changed to a `scrot … → Pictures` command in the 2026-06-29 pass).
- **Grouped the `super + F1`–`F12` app-launchers into one contiguous ascending block** in the cheatsheet (they were scattered among the other launchers), per the new ordering rule in `/kiro-create-keybindings`.
- **Guardrail against shipping generated cheatsheets:** added a `.gitignore` rule for `keybindings.html`/`keybindings.pdf` plus an `up.sh` commit-guard that aborts the push if either is ever tracked — they are generated on demand by the kiro-keybindings app, never committed.

### Technical Details
- Removed the two `commands/custom` `<property>` entries (`<Primary><Alt><Shift>F1`, `<Primary><Super><Shift>F1`) from `xfce4-keyboard-shortcuts.xml`.
- Restored the `Print` `<property>` value to `xfce4-screenshooter -f` and updated the matching `keybindings.txt` line.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`
- `.gitignore`
- `up.sh`

### Files Removed
- `etc/skel/.config/xfce4/keybindings.html`
- `etc/skel/.config/xfce4/keybindings.pdf`

## 2026.06.29

### What Changed
- **Trimmed the Whisker Menu favorites** — removed the six tweak/builder tools that now live in the new "Kiro Apps" application menu (Arch Linux Tweak Tool, Kiro ISO Builder, ArchLinux Betterlockscreen, Alacritty Tweak Tool, Fastfetch Tweak Tool, Fish Tweak Tool). Favorites now keep only Thunar, Firefox, Alacritty (terminal), Kiro News, and Kiro Assistant. The tools remain one click away under the Kiro Apps menu folder; this just declutters the favorites strip.
- Added a lock-screen keybinding: `Ctrl + Alt + r` now launches `archlinux-betterlockscreen`. Ported the binding from the ohmychadwm sxhkd config so XFCE matches the rest of the Kiro line. The `<Primary><Alt>r` slot was previously unused.
- Added the `fastfetch-tweak-tool` keybinding: `Ctrl + Alt + z` now launches it. Fetched the live binding set in the Kiro VM and ported it back so the source matches the running session.

### Technical Details
- Added two `commands/custom` properties to `xfce4-keyboard-shortcuts.xml` (`<Primary><Alt>r` lock screen, `<Primary><Alt>z` fastfetch-tweak-tool) and mirrored both in the human-readable `keybindings.txt`. `keybindings.html`/`keybindings.pdf` are generated artifacts and remain stale until regenerated via `kiro-keybindings-html.py`.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`

## 2026.06.28

### What Changed
- Regenerated the XFCE keybindings cheatsheet to catch up with the source rebind committed in `0eb6297`: `Ctrl + Alt + s` now launches `fish-tweak-tool` (was `spotify`). The cheatsheet was stale (last built 2026.06.14) and didn't reflect the change.
- Split the Plank dock config out into the new standalone **kiro-plank** package. Removed `etc/skel/.config/plank/` from this repo so the dock ships and updates independently.

### Technical Details
- Re-parsed `xfce4-keyboard-shortcuts.xml` (the real source) and rewrote `keybindings.txt` (103 binding lines, 6 populated sections — 4 Layout/Tiling and 5 Multi-monitor omitted as XFCE has none). Re-rendered `keybindings.html` + `keybindings.pdf` via `kiro-keybindings-html.py` (pure transform of the `.txt`). Header bumped to today. No XML edits this session — only the generated reference catches up.
- Plank split: the launchers were present in this source tree but were **never** packaged by the kiro-xfce PKGBUILD (it only copies Thunar/xfce4/autostart), so no installed file moves between packages — the split is purely a source-tree cleanup plus a new additive package. Also dropped the stale `/etc/skel/.config/plank` line from the build recipe's `readme.install`.

### Files Modified
- `etc/skel/.config/xfce4/keybindings.txt`
- `etc/skel/.config/xfce4/keybindings.html`
- `etc/skel/.config/xfce4/keybindings.pdf`
- `etc/skel/.config/plank/` (removed — moved to kiro-plank)
- `~/KIRO-PKG-BUILD-APPS/kiro-xfce/readme.install` (dropped plank line)

## 2026.06.14

### What Changed
- Removed the three conky keybindings from XFCE (`Super + c` conky-toggle, `Ctrl + Alt + Page_Up` / `Ctrl + Alt + Page_Down` conky theme rotation). Edited at the real source (`xfce4-keyboard-shortcuts.xml`) and regenerated the cheatsheet.

### Technical Details
- Deleted the `<Super>c` (conky-toggle), `<Primary><Alt>Page_Up` (conky-rotate -n) and `<Primary><Alt>Page_Down` (conky-rotate -p) custom-command nodes from the xfconf shortcuts channel. Re-rendered `keybindings.txt` (now 104 bindings) and `keybindings.html` + `keybindings.pdf` via `kiro-keybindings-html.py` (pure transform of the `.txt`); header bumped to today.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`
- `etc/skel/.config/xfce4/keybindings.html`
- `etc/skel/.config/xfce4/keybindings.pdf`

## 2026.06.08

### What Changed
- Rebound `Super + F9` from `lollypop` to `virt-manager` in `xfce4-keyboard-shortcuts.xml`, matching the distro-wide change applied across all Kiro environments.
- Regenerated the XFCE keybindings cheatsheet to catch up with source changes made to `xfce4-keyboard-shortcuts.xml`: `Ctrl + Alt + d` is now `obs` (was the show/hide-desktop WM action), and `Super + Ctrl + s` → `kiro-keybindings` (the universal cheatsheet hotkey) is now reflected in the cheatsheet.

### Technical Details
- `Super + F9`: changed the `<Super>F9` custom-command value from `lollypop` to `virt-manager`.
- `Ctrl + Alt + d` moved from the Window Management section to Applications & Launchers (it launches an app now, not a WM action), matching how every other Kiro cheatsheet sorts `obs`. Added the `Super + Ctrl + s` launcher line. Header bumped to today + unified generator name; the `Source:` line made repo-relative. Re-rendered `keybindings.html` + `keybindings.pdf` via `kiro-keybindings-html.py` (pure transform of the `.txt`).

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`
- `etc/skel/.config/xfce4/keybindings.txt`
- `etc/skel/.config/xfce4/keybindings.html`
- `etc/skel/.config/xfce4/keybindings.pdf`

## 2026.06.01

### What Changed
- Added an XFCE command shortcut `super + ctrl + s` (`<Primary><Super>s`) that
  launches `kiro-keybindings`, the new searchable Qt6/PySide6 keybindings
  cheatsheet (a cross-desktop Kiro feature). `super + ctrl + s` is the universal
  cheatsheet hotkey now used across all Kiro desktops ("S" = Shortcuts;
  AZERTY-safe).

### Technical Details
- Registered as a custom command shortcut under the `<commands>/custom` node of
  the xfconf keyboard-shortcuts channel, mirroring the existing entries.
- XFCE is a full desktop, not a tiling WM, so it has no `keybindings.txt`
  reference file (that artifact is TWM-only) — only the xfconf XML changed.

### Files Modified
- `etc/skel/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-keyboard-shortcuts.xml`

## 2026.05.31

### What Changed
- Bound `Super+o` to the existing "Open Claude Here" Thunar custom action, so
  pressing Super+o in a focused Thunar window opens Claude Code in an Alacritty
  terminal at the folder being viewed. The custom action (`open-claude`,
  `alacritty --working-directory %f -e claude`) already shipped in `uca.xml`;
  only the keyboard shortcut was missing.

### Technical Details
- Thunar stores per-custom-action shortcuts in `accels.scm` keyed by
  `<Actions>/ThunarActions/uca-action-<unique-id>`. Added one line mirroring
  the existing `open-terminal → F4` binding.
- Chosen as a Thunar-internal shortcut (not a global sxhkd/WM bind) because the
  viewed-folder path is only available inside Thunar via `%f` — Thunar 4.20
  exposes only the folder basename in the window title, and the daemon's cwd
  doesn't track the viewed folder. Lives in edu-xfce (the sole owner of Thunar
  skel config) so it reaches every Thunar-using desktop, not just chadwm.

### Files Modified
- `etc/skel/.config/Thunar/accels.scm`

## 2026.05.25

### What Changed
- De-brand (user-visible): the xfce4-screenshooter saved config had
  `title=ArcoLinux`. Changed to `title=Kiro`. Part of the ecosystem-wide
  arcolinux de-brand sweep.

### Files Modified
- `etc/skel/.config/xfce4/xfce4-screenshooter`

## 2026.05.21

### What Changed
- Initial markdown scaffold added per the ecosystem MD-scaffold rule ([HQ/CLAUDE.md](/home/erik/Insync/Kiro/Kiro-HQ/CLAUDE.md#required-markdown-scaffold-every-repo)).
- Stubs created for `CHANGELOG.md`, `CLAUDE.md`, `IDEAS.md`, `TODO.md` (whichever were missing).
- README rewritten with real install/usage content (replaced earlier one-line stub) where applicable.

### Files Modified
- CHANGELOG.md (created)
- CLAUDE.md (created where missing)
- IDEAS.md (created where missing)
- TODO.md (created where missing)
- README.md (rewritten where it was a stub)
