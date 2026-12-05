<p align="center">
  <img src="kiro.jpg" alt="Kiro" width="220" />
</p>

# kiro-xfce

> **Testing twin** of [kiro-xfce](https://github.com/kirodubes/kiro-xfce): installs instead of it (`provides`/`conflicts`) to test changes before they reach the released package. Not for daily use.

Educational / tutorial repository for [Xfce 4](https://www.xfce.org/), the lightweight classic desktop environment. Part of the `~/EDU/` learning series — Erik's Xfce defaults dropped on top of a fresh Arch / Kiro install.

## What's in this repo

- `etc/skel/` — Xfce user config (xfconf settings, panel layout, autostart entries) that lands in `/etc/skel/`.
- `usr/share/kiro-xfce/kiro-atelier/` — an offline page that shows what Kiro Atelier can do. Thunar's right-click
  action "Paint with Kiro Atelier" on pictures runs Kiro Atelier when it is installed and opens this page when it
  is not. Rebuild it with `tools/make-atelier-page.py` after the style gallery is repainted.
- `super + ctrl + s` — opens the searchable keybindings cheatsheet (`kiro-keybindings`), the universal cheatsheet hotkey across all Kiro desktops.
- `setup.sh`, `up.sh`, `cleanup.sh` — standard EDU bash scaffold.

## Installation

### From `nemesis_repo` (recommended)

```ini
[nemesis_repo]
SigLevel = Never
Server = https://erikdubois.github.io/$repo/$arch
```

```bash
sudo pacman -Syu
sudo pacman -S kiro-xfce
```

You'll also need Xfce itself:

```bash
sudo pacman -S xfce4 xfce4-goodies
```

### Manual

```bash
git clone https://github.com/kirodubes/kiro-xfce.git
cd kiro-xfce
sudo cp -r etc/skel/. /etc/skel/
```

Existing users can pull the config into their own home:

```bash
cp -rT /etc/skel ~/
```

## Websites

Information : https://erikdubois.be

## Social Media

Youtube : https://www.youtube.com/erikdubois

<!-- KIRO-FUNDING-FOOTER:START — managed by Kiro-HQ/cascade-readme-footer.sh -->
## Help fund Kiro

Everything I build here stays free and open — always. If Kiro or any of these
tools have ever saved you time or taught you something, a small monthly
contribution helps keep the work going. Donations target break-even, nothing
more — the core always stays free for everyone.

- GitHub Sponsors: https://github.com/sponsors/erikdubois
- Patreon: https://www.patreon.com/c/kiroproject
- YouTube memberships: https://www.youtube.com/@ErikDubois/join
- Ko-fi: https://ko-fi.com/erikdubois
- PayPal: https://www.paypal.me/erikdubois
<!-- KIRO-FUNDING-FOOTER:END -->

## License

See [LICENSE](./LICENSE).
