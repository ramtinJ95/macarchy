# Macarchy user guide

[Back to Macarchy](../README.md) · [Development](development.md)

Detailed setup, customization and troubleshooting reference.

- [Install](#install) · [Permissions and resume](#permissions-and-resuming-setup) · [Configuration backups](#existing-configuration-and-backups)
- [Everyday use](#everyday-use)
- [Screenshot capture](#capture-a-screenshot)
- [Themes](#bring-an-omarchy-theme)
- [Screensaver](#choose-your-screensaver-image)
- [Animated screensaver](#show-the-animated-screensaver)
- [Configuration](#make-it-yours)
- [Updates and removal](#updates-diagnostics-and-removal)

## Install

You need **Apple Silicon, macOS 26, working [Homebrew](https://brew.sh/) at
`/opt/homebrew`, and Xcode Command Line Tools**. Intel, Rosetta, older macOS and
custom Homebrew prefixes are unsupported. The installer checks prerequisites;
it does not install Homebrew or CLT. Use the [README one-command quickstart](../README.md#install)
in an interactive terminal. The [installer reference](install.md) explains the
mutable-main script trust boundary, inspect-first option, exact-formula review,
cancellation and repair. A new install opens guided setup; an installer rerun
only verifies the existing release and prints setup/resume/update commands.

The installer avoids unrelated automatic upgrades and cleanup during
Macarchy installation. Guided setup opens one selection menu: use Up/Down to
move, Space to toggle, and Enter to review. Providers, optional presets, native
settings and individual optional packages appear together. Core components start
selected; package-only extras start off. The desktop choice includes tiling and Macarchy's default keybindings.
Package-only choices do not enable optional presets; selected providers still
require their dependencies, shown as required rather than independently toggleable.
Optional package selections are saved in a personal Brewfile beside the profile.
Native settings cycle through unmanaged, true and
false. Press q or Ctrl-C to cancel without saving.

The menu saves a small profile and displays the unified plan. One default-no
**Install & apply** confirmation authorizes its reviewed missing packages,
configuration adoptions, writable native starters, listed backup-and-replace
operations, native settings and service changes. Setup then installs
and configures those selections without a separate apply or keybindings command.
Blocked prerequisites still stop setup visibly. An interactive terminal is required.

For skhd and yabai, approved setup registers and starts missing native user services.
Rollback and teardown restore its previous running/stopped state and remove only
an unchanged registration created by Macarchy. Existing/custom LaunchAgents are
not replaced; explicitly disabled or failed loaded services require attention.
Accessibility grants remain manual; yabai must observe an ordinary application
window with Accessibility references before setup can succeed. Empty native configuration directories may
remain after rollback or teardown; user configuration is not deleted.

Enabled zsh, Kitty, Atuin, Starship and Neovim receive writable user configurations
at their standard application paths, separate from generated state. The plan shows
their destinations before creation. Add `--full` to `setup guided` to review exact
starter contents and the complete inventory. For a retained profile, use
`macarchy setup guided --resume --full` with the same profile/state options,
including pending starters and replacement proposals; review before confirming
changes. `setup plan --full` does not prepare that guided starter inventory.
JSON retains the complete report for the selected command. Absent-only starters
remain user-owned and survive failures and teardown. Existing zsh, Kitty and Neovim entries can instead
use the [reviewed backup-and-replace path](#existing-configuration-and-backups).
Declining Install & apply creates no starters or replacements; the saved profile
and any earlier permission/trust grants remain. Retained v0.9.6 questionnaires
still resume at their originally reviewed paths; upgrading does not relocate them.

**Already have a profile?** Use `macarchy setup plan --profile /path/to/profile.toml`
and the [profile-driven workflow](#make-it-yours) instead. Guided setup will not
overwrite an existing profile.

Selected third-party packages need their own trust approval. Native Homebrew
installers may ask for an administrator password through sudo; Macarchy does not
collect it. Pi, when selected, requires manual installation with
`npm install --global @earendil-works/pi-coding-agent`. Installing an optional app
does not enable its integration or authorize access to protected data.

Macarchy keeps **normal SIP**, does not use yabai's scripting addition, and
does not grant permissions for you. It sends no telemetry. Homebrew owns package
installers and dependencies; their effects are not rolled back with configuration.

### Existing configuration and backups

For selected zsh, Kitty and Neovim components, guided setup offers to replace
conflicting `~/.zshrc`, `~/.config/kitty/kitty.conf` and `~/.config/nvim/` with
Macarchy starters. Each replacement starts selected in the review menu; deselect
it to keep the existing entry. Keeping it may require preparing the native theme
connection yourself; it does not silently merge or repair an incompatible source.
Atuin and Starship retain their absent-only starter behavior.

Before the single default-no Install & apply confirmation, review exact original
paths, starter contents and timestamped sibling backup destinations:
`<original-path>.macarchy-backup-<UTC timestamp>-<unique ID>`. For a dotfile-managed
symlink, only the link moves; its target is never modified. Ordinary reapply and
updates do not repeat replacement or reset your edits.

Teardown restores a copy of the original, or the original symlink with its exact
target spelling. Before restoration it moves the current starter—including any
edits—to another timestamped sibling backup. Neither the original backup nor the
retained starter is consumed or automatically deleted. `macarchy setup status`
and `macarchy setup doctor` list recorded backup paths, including after teardown.
While restoration is required, missing, changed or retargeted originals block it;
keep those backups intact. After successful restoration, the backups are archives
you may keep or delete yourself; deleting them no longer affects health.
Interrupted replacement/restoration uses the reported `macarchy setup recover`
path, not another replacement or manual receipt deletion.

### Permissions and resuming setup

Permissions remain manual and belong to the actual launching context, not every
Macarchy invocation. Guided setup opens the relevant **System Settings → Privacy
& Security** pane and checks real results; enabling a toggle alone is not proof.

| Permission | Why and how setup checks it |
| --- | --- |
| Accessibility for yabai and skhd | Tiling/Space control and desktop shortcuts. Setup installs selected packages first, shows their resolved binaries and guides manual enablement before managed startup. Keep an ordinary application window open so yabai can verify Accessibility window references. |
| Accessibility for the SketchyBar-launched `macarchy-menu` helper | Opens the front app's native Apple menu. After the bar exists, setup checks through that running service and can ask macOS to identify the responsible entry. The printed bar/helper paths describe a launch chain, not interchangeable permission rows. A terminal helper check is not bar verification. |
| Automation to System Events | Matches macOS light/dark appearance. After explicit confirmation, setup requests native consent and verifies a read plus setter authorization without changing appearance. A grant here proves only this invocation. |
| Selected optional native preferences/features | Setup names the recipient for selected native-preference Automation. Screen capture, clipboard access and other optional actions have their own documented native grants; package installation is not permission consent. |

The default bar's System Events check is informational: its Apple-menu action
needs Accessibility, not appearance Automation. Accessibility and Automation
results are reported independently; a timeout or failed observation means **could
not verify**, not necessarily denied access.

Default setup cannot verify **keybinding-origin System Events Automation** from
a terminal. Open the theme browser with **Command–Shift–T** and select a theme of
the opposite macOS light/dark appearance to request consent in that context.
All three bundled themes are dark. If macOS is already dark, first choose Light
in **System Settings → Appearance**, then use the keybinding to apply a different
bundled theme. A same-appearance selection does not request consent. After a
denial, enable **System Events** for the responsible app identified by macOS in
**Privacy & Security → Automation**. Terminal resume/status/doctor still report
that keybinding context as unverified even if access was granted there; this is
an explicit verification limit, not a claim of denial. A successful terminal
grant does not authorize menu, keybinding or background launchers. Explicit
interactive theme selections may request consent; inspection and automatic
background operations never do.

Read the final result, not just a saved-profile message or `plan [ready]` heading:

- **Blocked before configuration:** the profile and any installed packages or
  earlier grants can remain. Resolve the named prerequisite; no working desktop
  is implied. Failed provider startup may roll configuration back; read its
  restoration/recovery result.
- **Configuration applied; permissions incomplete:** configuration remains, but
  named features are unavailable or not yet verified. Default desktop setup
  reports the keybinding-origin limit above even when its terminal checks pass.
- **Applied but theme verification incomplete:** a read-only Atuin, eza or
  Starship deadline retains configuration, not proof of healthy theming. Follow
  the named reconciliation command (normally `macarchy reconcile`), then check
  `macarchy doctor`. Genuine probe errors still fail and can trigger rollback.

For a saved questionnaire, use:

```sh
macarchy setup guided --resume
macarchy setup status
macarchy setup doctor
```

Reuse any original custom `--output-profile`, `--machine-profile` and `--state-root`
options with guided resume. For status/doctor, the portable-profile option is
`--profile`, not `--output-profile`. Resume does not rewrite the saved profile,
reinstall satisfied packages or request already verified native grants. If
configuration is current it continues with permissions only; otherwise a fresh
review is required. With no saved profile, use `macarchy setup guided`.
If setup reports an interrupted transaction, follow its `macarchy setup recover`
instruction first; do not delete state or rerun the installer as a permission fix.

With desktop defaults applied, open Kitty, check tiling and SketchyBar, and try
the theme browser and effective shortcuts below. Status and doctor explain
remaining configuration, runtime or permission gaps; a rendered menu alone does
not establish a working desktop.

## Everyday use

To reapply only yabai configuration (including its wallpaper callback), preview
with `macarchy desktop apply --yabai-only --dry-run`, then run
`macarchy desktop apply --yabai-only`. This may restart yabai and run its configured
trusted hook; it does not reload SketchyBar, change keybindings, or reconcile theme
adapters. Use `macarchy reconcile wallpaper` separately when needed. Homebrew
callback paths follow the installed command link; upgrading does not automatically
rewrite older generated configurations.

```sh
macarchy menu                         # Profile editing, native viewers and maintenance checks
macarchy theme browse                 # Preview themes and backgrounds, then Apply
macarchy theme list
macarchy theme set kanagawa-wave
macarchy theme next
macarchy theme background next
macarchy theme undo                   # Return to the previous theme or background
macarchy theme favorite add tokyo-night # Listed first in every theme list
macarchy theme list --search "tok ni"   # Every word starts a word of a theme
macarchy keybindings show --effective # Search the managed shortcut list
macarchy setup status
macarchy setup doctor
```

`macarchy theme undo` steps back through the last 50 theme and background changes;
there is no redo.

`macarchy theme set <theme> --dry-run` shows what activation would change in every
enabled consumer, the generated files it reads, when the change shows, and every
preflight failure, without writing anything. It ends with a digest; `macarchy theme
set <theme> --reviewed <digest>` applies exactly that plan and refuses if the theme,
its background, the enabled consumers or the active theme changed since the review.

In the theme browser, Review or Command-R shows the same plan for the selected theme
and background. Apply Reviewed applies exactly that plan; if the theme changed
elsewhere in the meantime, the browser refuses and asks you to review again. Edit
Profile opens your portable profile, where consumers are turned on or off.

In the theme browser, Add Favorite or Command-D stars the selected theme. The action
menu lists starred themes under Appearance and finds any installed theme as you
type; choosing one applies it.
`macarchy theme favorite add|remove|list` keeps your favorite themes at the top of
`macarchy theme list`. A search matches a theme when every word you type starts a
word of its name, identifier or appearance, ignoring case and accents, so
`tok ni` finds Tokyo Night.

The default shortcuts include **Control–Option–Space** for the action menu,
**Command–Shift–T** for the theme browser and **Command–K** for the keybinding
viewer. The action menu offers configuration, themes/backgrounds, keybindings, screenshots, image preparation, clipboard history, keep-awake, the animated screensaver, microphone controls and maintenance:
use j/k or arrows to navigate, / to focus search, and Return to open. In search,
letters type normally; Escape returns to the list without clearing the filter.
Escape from the list dismisses. A highlighted row and mode hint show keyboard
focus. It closes before handing off to the existing viewer or terminal. Browsing changes nothing.
The native viewers use six-point accent focus outlines matching the desktop highlight.
The theme picker previews the outline with its
selected palette. These window-local borders need no extra permissions or border-service changes.
Maintenance checks run `setup plan`, `setup status`, `setup doctor`, or `update check`
in a centered, floating ordinary Kitty window. Every menu-launched terminal inherits
its native appearance settings, including square or rounded corners, fonts and spacing;
Macarchy supplies the active palette, not separate terminal decoration. The existing
desktop focus-ring provider decorates these windows normally.
Setup checks use the commands' normal portable
and machine profile defaults, including existing symlinks; `menu --profile PATH
--machine-profile PATH` forwards custom inputs to editors and setup checks. Output and the exit
result stay visible until Enter closes the window; checks never apply or install.
**Review & apply configuration** displays the existing layered profile's setup plan
and asks before authorizing its package installation, configuration adoption,
preferences and provider/service changes. It neither creates an onboarding profile
nor implicitly recovers interrupted setup. Changed plans require another review.
**Review & update Macarchy** reads the current stable release without writing the
update cache, shows installed/release/local-tap versions, then asks before refreshing
Homebrew metadata and upgrading only Macarchy. A changed release stops the upgrade;
a lagging tap reports packaging pending. Installation verification uses the existing
update workflow. Declining either review changes no configuration or packages;
declining update also leaves its cache and Homebrew metadata untouched. These actions
retain their results in the same window. Updates do not apply profiles or restart providers.
The managed SketchyBar clock includes a circular-arrow indicator when a newer stable
Macarchy release is known. Hover for details; click to open **Review & update**.
When it shows only a failed check, a click retries the check instead. Its
minute-by-minute cache refresh checks GitHub when the last attempt is at least six
hours old, or 15 minutes old if it failed. Failed checks show a warning without
discarding a previously known update. It never refreshes Homebrew metadata
or installs packages in the background. `MACARCHY_DISABLE_UPDATE_CHECKS=1` in
SketchyBar's environment disables automatic network checks while retaining cached
indicators; clicking a failed-check warning still checks at once.
Disabling the clock also removes this companion and its polling. After upgrading,
use **Review & apply** to activate changed generated bar configuration; installation
alone does not reload it. Personal native bar configurations can override defaults.
Update check refreshes its local check cache. Maintenance launch requires Kitty and
running yabai. Before launch, it replaces the `macarchy-maintenance` runtime rule,
matching only Kitty's fixed `Macarchy Maintenance` title, to float and center it.
The rule remains until yabai restarts (or `yabai -m rule --remove macarchy-maintenance`)
and is renewed on each launch; no config-file edit, remote control or service restart
is needed. Rule failure is reported rather than silently opening a tiled window.

Configure opens the portable profile, machine overrides, or the personal native
skhd override in Neovim. It edits the physical user source,
preserving dotfile links; missing profiles require confirmation before creation.
The editor uses an ordinary Kitty window, with normal yabai tiling and native
titles—not the maintenance window's floating style. Kitty starts through macOS
LaunchServices so closing the menu's invoking terminal does not kill it.
Generated state is never an editing surface.

**Configure → Keybindings** opens the layered profile's `keybindings.override`
file, never the generated skhdrc. If none is declared, it offers a comment-only
`overrides/keybindings.skhdrc` beside the physical portable profile, then separately
reviews its profile connection and keybinding-only apply. Packaged defaults remain
live; personal chords add bindings or replace default commands. Disable default
identities through `[keybindings] disabled` in the profile. This uses Macarchy's
bounded skhd parser, not arbitrary modes, includes or process maps. Optional
metadata remains a separately declared input requiring reviewed apply.

In these menu-launched sessions only, saving the selected native override—or
`keybindings.disabled` in a profile editor—can reload already-managed, initially
converged keybindings. Unchanged effective bindings need no reload. Validation failures
retain the working generation and the saved edit. Source-path changes, other
settings, inputs outside the selected editor, adoption and stale sessions require review;
save never invokes full setup, installs packages, or changes native preferences.
Broken profiles remain editable without automatic apply; fix/review them and
reopen the editor to enable scoped saves. Other Neovim sessions are unaffected.

**Configure → Neovim** opens the authoritative configuration directory, like
`nvim ~/.config/nvim`, using your normal Neovim directory browser in the same
normally tiled editor. Custom configuration paths are respected. Existing files and writable plugin locks are
preserved. If no tree exists, it previews an absent-only LazyVim starter. It
separately reviews missing theme links, any Neovim profile changes, and the
Neovim-only connection before opening the editor; it never applies other tools.
An active Macarchy theme is required for a new connection. Existing owned legacy
configurations use the established writable/standard-path migrations.

Theme preparation supports LazyVim/lazy.nvim configurations loading `lua/plugins`;
other plugin managers are not inferred from arbitrary Lua. Conflicting personal
theme files are reported, not overwritten. Cancelling retains earlier approved
steps; failed connection does not undo saved profile intent or personal files.
Native Lua saves have **no automatic apply or plugin-restore hook**. Behavior
changes take effect next instance; normal Neovim startup may bootstrap its own
configured plugins. The existing narrow theme watcher remains responsible for
live palette repaint.

**Configure → Starship / Atuin / Kitty / zsh** opens the authoritative personal
source, preserving custom paths and dotfile links. First connections separately
review absent-only starters, profile intent and provider-scoped connections;
they never run full setup. Kitty also reviews preparing its canonical theme cache
without signaling the app. Approved preparation remains after cancellation.
Existing zsh hooks and Kitty override directories retain their shape and need
reviewed environment plan/apply. Legacy managed Kitty/zsh settings open their
profile section instead of copying or replacing the generated configuration.

Native-file save feedback is read-only: Starship/Atuin check TOML and theme seams;
Kitty/zsh do not evaluate arbitrary native syntax. Personal saves are not rolled
back. Starship takes effect on new prompts, Atuin on new invocations, and zsh in
new shells. Use Kitty's native reload; Macarchy does not signal or restart it.
Kitty override directories use Neovim's directory browser, without per-child save
validation.

**Configure → Desktop / Bar** opens a personal `/bin/sh` configuration. First use
separately reviews an absent-only starter beside the physical profile
(`overrides/yabai.sh` or `overrides/sketchybar.sh`) and its profile connection:
`[yabai] configuration = "overrides/yabai.sh"` or the corresponding `[sketchybar]`
field. Dotfile links are preserved. Existing legacy hook code is copied into an
absent starter before its declaration is retired; an existing personal file is
never overwritten. Managed profiles without this field keep their original rules.

Defaults run first; personal code can replace settings, rules, item placement or
items rather than merely add to them. Macarchy snapshots the selected file into
its generation—do not edit the generated entry point. Save feedback checks syntax
without executing code. After a successful editor exit, changed input is checked
again and activates **only yabai via restart** or **only SketchyBar via reload**.
A reviewed first connection also activates on editor exit. There is no every-save
restart, watcher, adoption, installation or aggregate apply. Changed profile layers,
source links, packaged defaults or provider generations invalidate the session.
Unrelated settings already pending before the editor opens also block scoped
activation; keep the personal edit and review desktop apply instead. Older
generations without enough baseline evidence require that same explicit review.

Native status is **partial**: yabai verifies process/Accessibility, completion and
its wallpaper callback; SketchyBar verifies completion, a stable item inventory
and canonical bar color, not your personal layout or item behavior. Keep Macarchy's
hidden bar ready marker and theme color. SketchyBar personal code uses the existing
three-second runner; detached/background work is unsupported. Theme changes also
reload the bar and re-execute personal code. Only the selected file is snapshotted
and syntax-checked, not dynamically sourced dependencies; use explicit paths for
those dependencies rather than assuming the personal file's directory is the
runtime working directory.

Syntax failure keeps the edit without activation. Runtime failure is reported and
uses existing provider recovery, but cannot undo arbitrary shell side effects.
Saved files and profile intent remain for repair; they are not silently reverted.

New curated bindings take effect through reviewed keybinding apply; updating
the executable alone does not change an already-generated shortcut configuration.
The browser can move inactive user-installed themes to Trash after confirmation;
built-in and active themes are protected.

The browser opens on the display with the pointer, also over full-screen apps, and
covers every display with the selected theme's background, blurred. Type to filter;
the first match is selected. Escape clears the filter, then closes the browser.
Return applies the selection, and a small panel reports the result and closes.
Command-Z undoes the last theme or background change, like `macarchy theme undo`.

Macarchy ships **Catppuccin Mocha, Tokyo Night, and Kanagawa Wave**. Theme changes
update supported running applications where possible. Some changes take effect
on the next prompt or launch; Codex and tuicr need a fresh session. Selected
Spicetify integration automatically restarts an already-running Spotify client
after refreshing its palette, which may briefly interrupt playback; a closed
client stays closed. Commands report these limits and failures
rather than treating every application as live-reloadable.

A running btop picks up a new theme by reloading `btop.conf`, which also resets box
toggles and presets changed inside btop since it started. btop does not fully redraw
after that layout change, so old boxes can linger on screen. Restart btop after
switching themes if you changed its layout.

Use Kitty's config reload for ordinary changes; shell startup changes need a
fresh login shell. Kitty does not guarantee live reload of window decorations.

### Capture a screenshot

Choose **Screenshot to clipboard** in the action menu, or press
**Control–Option–C** after applying the updated keybinding defaults.
The native macOS picker starts in region mode: drag to select, press Space to
switch to window selection, or Escape to cancel. The image goes directly to the
clipboard, without a screenshot file or clipboard-history service.

```sh
macarchy capture screenshot
macarchy capture screenshot --window
macarchy capture screenshot --save "$HOME/Pictures/capture.png"
```

`--save` additionally saves a PNG and copies that same image. The parent directory
must exist; an existing destination, including a symlink, is never overwritten.
This explicit save path uses a private temporary capture, removed after the
operation, rather than reading possibly unrelated current clipboard contents.
Don't hold Control during a file capture: macOS can redirect it to the clipboard
instead of producing the requested file. Saving and clipboard copying are separate
effects; if copying fails after saving, the error identifies the retained file.
`--json` reports only the outcome/path, not image data. Cancellation is not an error.

macOS owns the selector and screen permissions. If it denies access, review
**System Settings → Privacy & Security → Screen & System Audio Recording** for
the app/process responsible for the invocation. Terminal, menu and skhd launch
contexts may differ; Macarchy neither grants permissions nor automatically retries
a failed capture. Source-built CLI and menu captures were verified on macOS 26
with Kitty identified by macOS as the responsible app. First-use permission prompts
and skhd-launched captures are not yet qualified. The shared clipboard can still
be replaced by another application; Macarchy never restores an older clip.
Menu/shortcut failures display a native alert; CLI failures use
stderr and a nonzero exit. No capture, permission change or skhd reload happens
just by installing/building this code. Use the existing reviewed configuration
apply to activate the new shortcut; personal overrides and disabled chords remain
authoritative. Native macOS screenshot shortcuts are unchanged.

#### Annotate with Flameshot

Choose **Annotate screenshot** in the menu, or use **Control–Option–Shift–C**
after applying the updated defaults:

```sh
macarchy capture annotate
macarchy capture annotate --json
```

Select a harmless region, add arrows/shapes/text in Flameshot, then choose **Copy**.
Macarchy waits for completion and checks for a new clipboard image; it does not
save a file, enable history, change Flameshot preferences or manage its background
process. Flameshot retains its own Save/Upload controls: use Copy, not Upload, to
keep this workflow local. Other applications can still replace the shared clipboard.

The provider must be installed at `/Applications/Flameshot.app` and manually opened
before use. The standard package declaration uses the upstream
`flameshot-org/flameshot/flameshot-org-flameshot` cask. Homebrew's former `flameshot`
cask is disabled for failing Gatekeeper checks. **The upstream 14.0.0 cask uses the
same ad-hoc-signed application; changing taps does not fix signing.** Using it
requires your explicit trust decision and may require a manual, per-app **Open
Anyway** exception in macOS Privacy & Security. Macarchy does not grant trust,
bypass Gatekeeper, remove quarantine or grant Screen Recording permission. If you
do not accept that exception, keep using native screenshot capture instead.
An older Homebrew receipt may remain after moving the old app to Trash; this change
does not automatically migrate or uninstall it.

Flameshot 14 uses exit 2 for both cancellation and some capture failures. Therefore
Escape produces an explicit **aborted** error/alert, not a claim of successful
cancellation. Other failures retain provider diagnostics. A successful process
without a new image is also an error; there is no automatic retry or native fallback.
The existing native capture shortcut and cancellation behavior are unchanged.

### Copy text from a region

Choose **Copy text from region** in the action menu, or run:

```sh
macarchy capture ocr
macarchy capture ocr --json
```

Select readable English text; Apple Vision recognizes it on-device and copies
plain text, joining recognized lines with newlines. English (`en-US`) accurate
recognition with language correction is the current supported configuration,
not a promise of arbitrary language, handwriting or complex-layout accuracy.
There is no OCR-specific default shortcut; the existing capture shortcuts stay unchanged.

Escape reports `cancelled`; a blank region reports `noText` (with an informational
alert from the menu). Neither result writes the clipboard. Success reports
`copied`; stdout/JSON never contains recognized text. Errors remain explicit.
Do not hold Control during selection: macOS can redirect the image to the
clipboard instead of producing the requested file; Macarchy reports that as an
error and does not restore old clipboard contents.

The Apple screenshot picker writes a PNG in a private temporary directory.
Macarchy deletes it before recognition, including cleanup on capture failure;
cleanup failure stops publication and reports the directory for manual recovery.
A force-quit or system crash can leave that directory behind. No image/text
history, upload, telemetry or extra OCR application is enabled. Other clipboard
managers you run can still collect the resulting text.
Screen Recording permission belongs to the actual launching context, as with
native screenshots; Macarchy does not grant it or retry automatically.

### Prepare an image

To share a photo or screenshot without its location, camera details, or full size,
prepare a separate copy. Choose **Prepare an image** in the action menu, pick a
preset, then choose **Use clipboard image** or **Choose file…**. Macarchy saves the
result, copies it to the clipboard, and shows it in Finder. **Cancel**, in the
dialog or in the file panel, writes nothing. Menu failures show in an alert.

You can also run:

```sh
macarchy image prepare ~/Pictures/beach.heic --preset share
macarchy image prepare --clipboard --preset small
macarchy image prepare diagram.png --preset png --no-copy --reveal
macarchy image prepare photo.jpg --preset small --output ~/Desktop/photo-small.jpg
macarchy image prepare photo.jpg --preset share --json
```

The command needs exactly one source, either a path or `--clipboard`, and a
`--preset`. It copies the result to the clipboard unless you pass `--no-copy`, and
it shows the result in Finder only when you pass `--reveal`. `--json` reports the
saved path, the pixel size, the byte count, and whether only the primary frame was
used. Errors go to stderr with a nonzero exit.

The presets are:

| Preset | Format | Longest edge | Quality |
| --- | --- | --- | --- |
| `share` | JPEG | Up to 2048 px | 0.8 |
| `small` | JPEG | Up to 1280 px | 0.7 |
| `png` | PNG | Original size | Lossless |

Every preset applies the photo's orientation to the pixels and converts the colors
to sRGB. Macarchy never enlarges an image, so a source smaller than the limit keeps
its size. JPEG has no transparency, so `share` and `small` turn transparent areas
white, while `png` keeps them. For an animated GIF or another image with several
frames, Macarchy uses the primary frame and says so in its output.

The result holds the pixels, an sRGB color profile, and the three fields the
encoder writes about the new file itself: color space, width, and height.
Macarchy copies none of the original's EXIF, GPS, TIFF, XMP, or IPTC metadata, so
the location, camera, capture date, and captions stay in the original.

Macarchy saves the result beside the original as `<name>-<preset>.<ext>`, such as
`beach-share.jpg`. A clipboard image goes to `~/Downloads` as
`clipboard-<yyyyMMdd-HHmmss>-<preset>.<ext>`, named after the local time. Macarchy
never replaces a file. If the name is taken, it tries `beach-share-2.jpg`,
`beach-share-3.jpg`, and so on up to `-99`, and then stops with an error. With
`--output`, Macarchy saves to the path you give. That file must not exist, its
folder must exist, and its extension must match the preset: `.jpg` or `.jpeg` for
`share` and `small`, and `.png` for `png`. Macarchy only reads the original, so its
contents and modification date stay the same.

The clipboard copy is one item that holds the saved file and its image data.
Macarchy reads only PNG, JPEG, HEIC, and TIFF images from the clipboard. If the
clipboard has no image, Macarchy reports `The clipboard has no image.` and writes
nothing. If copying fails after the file is saved, Macarchy keeps the file, reports
`Saved <path>, but copying it to the clipboard failed`, and exits with an error.

Image preparation does not edit, crop, or enlarge images, and it does not write HEIC
or WebP. Macarchy refuses source files larger than 256 MiB.

### Clipboard history

Macarchy uses the Maccy app to keep your clipboard history. It adds a full clear
that also removes pinned items, and an automatic clear that runs once 24 hours have
passed since the last clear. Maccy is an optional package, and no
Macarchy upgrade or setup run installs it. To install it and record it in your
personal Brewfile, preview and then approve the addition:

```sh
macarchy setup add-packages cask:maccy
macarchy setup add-packages cask:maccy --approve 'digest-from-preview'
```

You can also run `brew install --cask maccy`. Open Maccy once, so that it creates
its settings, then turn on clearing and the automatic clear:

```sh
macarchy clipboard enable
```

Maccy keeps its settings and history in its own protected folder. The first time
Macarchy reaches it, macOS asks whether the app you ran Macarchy from, such as
Kitty, may access data from other apps. Choose **Allow** once. The action menu runs
its commands under the same app, so one answer covers both. If you refuse, enable,
status and clear stop with an error that names this permission and change nothing.
Allowing it lets every command you run in that app read other apps' data, not just
Macarchy. The automatic clear never reaches that folder, so it never raises this
dialog.

To see your history, choose **Clipboard history** in the action menu, run
`macarchy clipboard open`, or press Maccy's own shortcut, **Shift–Command–C** by
default. If Maccy is not running, Macarchy starts it and says to press the shortcut,
in an alert when you use the menu. Macarchy adds no keybinding. Maccy's own
**Launch at login** setting decides whether it starts at login, and
`macarchy clipboard status` reports whether Maccy is running.

```sh
macarchy clipboard status         # Maccy, clearing, the two settings, the automatic clear
macarchy clipboard status --json
macarchy clipboard open
macarchy clipboard clear          # Deletes everything, including pinned items
macarchy clipboard auto-clear off # Stops the automatic clear; `on` starts it again
macarchy clipboard disable
```

Enabling changes two Maccy settings. It turns on `clearOnQuit`, so Maccy clears its
unpinned history when it quits, and `clearSystemClipboard`, so that clear also empties
the clipboard. Macarchy saves each setting's earlier value in
`~/.config/macarchy/run/clipboard-maccy-settings.json` first. Running `enable` again
keeps the saved values and turns either setting back on if you turned it off.
`macarchy clipboard disable` puts back each setting that still has the value Macarchy
set. If you changed a setting in Maccy since, your change stays, and `disable` says
which one. Disabling never deletes history. Every other Maccy setting, such as the
history size, ignored apps and types, and **Launch at login**, stays Maccy's.

To clear everything, choose **Clear clipboard history** in the action menu. It asks
`Clear all clipboard history, including pinned items?` first. **Clear** goes ahead,
and **Cancel** changes nothing. `macarchy clipboard clear` does not ask, so scripts
can call it. Clearing needs `macarchy clipboard enable` first. A clear does this:

1. If Maccy is running, Macarchy asks it to quit. Maccy runs its own clear as it
   quits. If Maccy has not quit after five seconds, Macarchy stops with an error
   and deletes nothing. If Maccy quits later, open it again.
2. Macarchy deletes Maccy's history database, `Storage.sqlite` with its
   `Storage.sqlite-shm` and `Storage.sqlite-wal` files, from
   `~/Library/Containers/org.p0deje.Maccy/Data/Library/Application Support/Maccy/`.
   It also deletes `Documents/image.png` in the same container, the image Maccy's
   Shortcuts action saves, which no Maccy clear removes.
3. Macarchy empties the clipboard, which also covers a Maccy that was not running.
4. If Maccy was running, Macarchy starts it again in the background, now with an
   empty history.

A full clear, with **Clear clipboard history** or `macarchy clipboard clear`, deletes
pinned items too, and it cannot be undone. The automatic clear keeps pinned items.
Macarchy deletes only those exact files. It never follows a symbolic link or deletes
a folder. If anything other than an ordinary file has one of those names, Macarchy
deletes none of them, restarts Maccy if it was running, and reports the path.

Macarchy knows where Maccy 2.7.1 keeps its history. With any other Maccy version, or
when that folder is missing from the container, Macarchy deletes no files. Maccy's
own clear still runs if Maccy was running, and the clipboard is emptied, but pinned
items may remain. The menu says so in its confirmation, which then asks
`Clear unpinned clipboard history?`. The command exits with an error, and the menu
shows it in an alert, for example:

```text
Cleared Maccy's unpinned history and the clipboard, but pinned items may remain: Maccy 2.8.0 is not the supported 2.7.1, so its storage layout is unknown. Maccy restarted.
```

`macarchy clipboard enable` also turns on the automatic clear, which limits how long
a copied password or token stays in your history. Once 24 hours have passed since the
last clear, Macarchy asks Maccy to quit, so Maccy clears its unpinned history. Then
Macarchy empties the clipboard and starts Maccy again in the background. If Maccy is
not running, Macarchy starts it in the background for its own clear and quits it
again. Whatever is on the clipboard at that moment is gone too. Every clear of the
history restarts the 24 hours, so a full clear from the menu or
`macarchy clipboard clear` also postpones the next automatic clear.

A Macarchy launch agent,
`~/Library/LaunchAgents/io.github.ramtinj95.macarchy.clipboard-auto-clear.plist`,
checks once an hour while you are logged in. launchd skips the checks that fall while
the Mac sleeps, so a due clear runs within about an hour of the Mac being awake. The
automatic clear differs from a full clear in these ways:

- Pinned items survive it.
- It never reaches Maccy's protected folder or its settings, so it raises no
  permission dialog while you are away. It works with any Maccy version.
- It relies on `clearOnQuit` and `clearSystemClipboard`, which `enable` turned on,
  and cannot check them in the background. `macarchy clipboard status` reports when
  either setting changed in Maccy. While `clearOnQuit` is off, an automatic clear
  still empties the clipboard but leaves the history.

`macarchy clipboard auto-clear off` unloads and deletes the launch agent and its
record, `~/.config/macarchy/run/clipboard-auto-clear.json`. It does not change
Maccy's settings. `macarchy clipboard auto-clear on` starts it again, with a new
24-hour window, and needs clearing enabled. `disable` also turns the automatic clear
off, and running `enable` again turns it back on. Macarchy installs the launch agent
only when no file has its name, and it changes or deletes only the exact file it
wrote. If another file has that name, `auto-clear on` and `auto-clear off` stop with
an error that names the file and how to remove it, and status reports the conflict.
`enable` still turns on Maccy's settings and then reports that error. `disable` leaves
the settings on, because the automatic clear relies on them while it may still run;
it reports the error and restores them once the launch agent is off.

Status shows whether the automatic clear is on, whether its launch agent is loaded,
the last clear, the next one, and the last failure. If an automatic clear fails, for
example because Maccy does not quit within five seconds or is no longer installed,
Macarchy keeps the time of the last clear and tries again an hour later. It shows an
alert at most once a day:

```text
Automatic clipboard clear failed
Maccy did not quit within five seconds, so its history and the clipboard were not cleared. Run `macarchy clipboard clear` to clear now.
```

The launch agent logs to `~/.config/macarchy/run/clipboard-auto-clear.stdout.log`
and `clipboard-auto-clear.stderr.log` in the same folder. The logs never contain
clipboard content.

Macarchy never reads Maccy's history. Of the `macarchy clipboard` commands, only
`save` reads the clipboard, and only its image. Status reports the Maccy version,
whether it runs, whether clearing is enabled, the two settings, and the automatic
clear's state, but no items, titles, or counts. Maccy does not record
content that an app marks as concealed or transient, which is what password managers
do with copied passwords.

If clipboard history does not behave as expected, check these points:

- `macarchy clipboard status` shows what Macarchy sees. Every command except
  `status` and `save` reports
  `Maccy is not installed. Install it with: brew install --cask maccy` when Maccy is
  missing.
- If `enable` reports that Maccy has not run yet, open Maccy once and run it again.
  Settings written before Maccy's first start might not reach it.
- If Macarchy reports that its record of Maccy's settings is damaged, it no longer
  knows their earlier values. Set `clearOnQuit` and `clearSystemClipboard` in Maccy
  as you want them, delete the file it names, and run `macarchy clipboard enable` if
  you want clearing again.
- If Macarchy reports that its record of the last clear is damaged, the automatic
  clear stops and shows an alert. After you dismiss it, the next hourly check shows
  it again. No automatic clear runs while that alert is open. Run
  `macarchy clipboard auto-clear on` to start a new 24-hour window.
- Menu launches show failures in an alert.

#### Use history in the terminal

To use an older item in a terminal, pick it in Maccy's history first. Picking an
item makes it the current clipboard. For text, `pbpaste` then prints it:

```sh
pbpaste > notes.txt
pbpaste | grep error
```

For an image, `macarchy clipboard save` saves the image that is on the clipboard
now, to a new file or to standard output:

```sh
macarchy clipboard save ~/Desktop/shot.png
macarchy clipboard save photo.heic --json
macarchy clipboard save - > shot.png
macarchy clipboard save - --format jpeg | ssh devbox 'cat > shot.jpg'
```

The file's extension picks the format: `.png`, `.jpg` or `.jpeg`, `.tiff` or `.tif`,
or `.heic`. If the clipboard already holds that format, Macarchy saves its bytes
unchanged. Otherwise Macarchy converts the image at its own size and keeps its color
profile and its metadata, where the new format can hold them. To share a copy without
metadata, use `macarchy image prepare --clipboard --preset share`. JPEG has no
transparency, so transparent areas turn white. The file must not exist, and its folder
must exist. Macarchy never replaces a file. On success, the command prints a line such
as this one:

```text
Saved the clipboard image to ~/Desktop/shot.png (PNG, 412 KB).
```

`--json` reports the saved path, the format as a type identifier such as
`public.png`, the byte count, and whether Macarchy converted the image.

With `-` instead of a file, Macarchy writes only the image to standard output. The
format is PNG unless you pass `--format jpeg`, `--format tiff`, or `--format heic`.
If standard output is a terminal, Macarchy refuses and suggests a redirect such as
`macarchy clipboard save - > image.png`. Errors go to stderr.

`save` reads only PNG, JPEG, HEIC, and TIFF data from the clipboard, and it works
without Maccy. If the clipboard has no image, Macarchy reports
`The clipboard has no image. For text, use pbpaste.`, writes nothing, and exits with
an error.

#### Reuse several items

Maccy 2.7.1 cannot select several items at once or paste them as a stack, so
Macarchy adds no paste queue. To paste several earlier items in order, reuse them
one at a time:

1. Open the history with **Clipboard history** in the action menu or with
   **Shift–Command–C**.
2. Select the first item you need and press **Return**. Maccy puts it on the
   clipboard.
3. Paste it with **Command–V**.
4. Repeat these steps for each remaining item.

**Option–Return** puts the item on the clipboard and pastes it in one step. For
that, Maccy needs the Accessibility permission in **System Settings → Privacy &
Security → Accessibility**.

To keep an item you reuse often, select it in the history and press **Option–P**,
Maccy's default pin shortcut. Maccy keeps pinned items at the top of the history and
gives each one its own keyboard shortcut. When the history is full, and when Maccy
runs its own clear, Maccy removes only unpinned items. Press **Option–P** again to
unpin the item. Maccy's **Pin to** setting can move pinned items to the bottom
instead. A full clear, with **Clear clipboard history** or `macarchy clipboard clear`,
deletes pinned items too.

### Your own scripts

List executables in the profile to run them after every theme activation,
including the initial activation made by `macarchy setup apply`, and when
Macarchy is torn down:

```toml
[scripts]
run = ["scripts/notify-theme"]
```

Declare at most eight distinct scripts. A machine profile’s `run` list replaces
the portable profile’s list. Paths are relative to the profile and must stay
beside it. Run `macarchy setup apply` after changing the list. Each script runs without a shell, so it needs an
interpreter line such as `#!/bin/sh`. It must belong to you, be executable, and
all resolved ancestor directories must belong to you or root. Neither the script
nor any ancestor may be group/other-writable or have an ACL granting changes;
deny-only ACLs (such as the home directory’s deny-delete rule) are fine.
Otherwise it is refused. It gets 10 seconds. Macarchy stops the script and its
original process group on timeout, cancellation, or SIGINT/SIGTERM/SIGHUP, and
stops that group when the script exits. Descendants that deliberately leave the
group may survive; scripts are trusted user code, not sandboxed. Cancellation
also prevents later scripts from starting.

Each script receives `MACARCHY_EVENT` (`apply` or `teardown`),
`MACARCHY_THEME_ID`, `MACARCHY_APPEARANCE`, `MACARCHY_THEME_FILE` (the active
`theme.json`), one `MACARCHY_<ROLE>` per palette role (for example
`MACARCHY_BACKGROUND`, `MACARCHY_MUTED_TEXT`) and `MACARCHY_ANSI_0` to
`MACARCHY_ANSI_15`, each `#rrggbb`, plus `PATH=/usr/bin:/bin:/usr/sbin:/sbin`,
`HOME`, `USER`, `LOGNAME`, `TMPDIR` and `LANG`. `macarchy theme status` shows
each script's last result as the `user-scripts` consumer; a failing script shows
the start of what it wrote to standard error.

### Match the macOS accent to the theme

The optional `macos-accent` consumer maps the theme's semantic accent to the
nearest macOS color preset by hue. Very dark, very light and nearly gray colors
use graphite. It is off by default. Add this to your portable or machine profile,
review `macarchy setup plan`, then run `macarchy setup apply`:

```toml
[macos_look]
accent = true
```

The machine layer can set `accent = false` to override the portable profile.
Only the applied profile enables the consumer; editing the file alone does not.
`macarchy theme status` and `macarchy doctor` report support and the current and
desired preset names. A failure is optional: it is reported without rolling back
the canonical theme.

Private AppKit functions are isolated in the short-lived `macarchy-look`
executable, never loaded by the main CLI or core. It ships beside `macarchy` and
has a 20-second process limit, readback and revert on mismatch. Source builds
must also build it (`swift build --product macarchy-look`). The tested-build
allowlist contains **25G83** (macOS 26.6.2), qualified in a disposable guest:
System Settings Appearance controls repainted live between purple and blue
without restarting the app. Other applications' repaint behavior is not
qualified. The Mac mini host's **25G241** is untested and unsupported.
Other builds and missing functions/helpers report unsupported without changing
the accent. There is no untested-build override and no new permission grant.
A hardware-matched accent is left unchanged because it cannot be restored
once changed.

The first write records the original preset. Later theme changes never replace
that original. A pending target is recorded before each native write, so a helper
crash, timeout or failed confirmation cannot lose restoration ownership.
On `setup teardown`, or a later setup apply with `accent = false`, Macarchy
restores the original if the current accent equals its last confirmed or pending
preset. An already-original value stays; a different, user-chosen value stays
and is reported as kept in setup's text and JSON output, including deferred
commit recovery. Failed restoration retains the record for a retry,
including when a macOS upgrade leaves the helper unsupported. This record is
not a second theme authority: the active theme still determines the desired color.

### Set the macOS icon & widget style from a theme

The optional `macos-icon-style` consumer is off by default. Enable it through
the applied profile (the machine layer can override the portable layer):

```toml
[macos_look]
icon_style = true
```

Review `macarchy setup plan`, then run `macarchy setup apply`. A theme opts in
separately, in its canonical **theme.toml** manifest:

```toml
[macos]
icon_style = "tinted"
```

This optional table keeps `schema_version = 1`. Only `default`, `dark`,
`clear` and `tinted` are accepted; unknown keys and values are errors.
The declaration is carried into the generation's normalized `theme.json`.
Older generations and Omarchy imports leave it unset. Editing these options
invalidates a cached generation and any earlier apply review, even when the theme
ID is unchanged. Themes without macOS options retain their existing digests.
An unset theme makes no
native write and reports **theme does not set an icon style**; it does not
reset the style or discard an earlier original.

| Theme value | Native style | Tint |
| --- | --- | --- |
| `default` | RegularLight | Keep the stored tint and custom color |
| `dark` | RegularDark | Keep the stored tint and custom color |
| `clear` | ClearLight / ClearDark, by theme appearance | Keep both tint fields |
| `tinted` | TintedLight / TintedDark, by theme appearance | Other, using `semantic.accent` |

The same isolated `macarchy-look` helper checks the SkyLight class and every
selector's exact ABI before calling it, then saves, reads back the full stored
triple and reverts on mismatch. The icon control has its own tested-build
allowlist; missing helpers, missing capabilities and untested builds report
unsupported without writing. Source builds must also build `macarchy-look`.
There is no untested-build override or new permission grant.

The first write preserves the original style, tint and custom color. Every
later write journals its full intended value before mutation. Teardown, or
setup apply with `icon_style = false`, restores that original only when the
current value matches Macarchy's last confirmed or pending value. A later user
choice is kept and reported, including deferred setup commit recovery.
Failed restoration retains the record and blocks retirement rather than
losing the original.

Custom tint restoration compares **eight-bit #rrggbb**, not the exact stored
floating-point components. If the original tint is **Hardware**, restoration
sets only the original style and keeps the current tint; the result explicitly
reports this partial restoration. Non-tinted styles do not reset custom tint.

Native qualification currently covers **macOS build 25G83**: four style choices,
helper/native-defaults readback, live Dock/Finder changes without restarting those
processes, unset no-write, and public profile-disable restoration/kept-user-choice.
Widgets were not separately observed. Other builds remain unsupported.

Unified `macarchy setup teardown` restores recorded icon/accent values even
after theme switches or undo, while keeping later user choices. A concurrent
theme switch can require a retry; follow the [removal guidance](#updates-diagnostics-and-removal)
rather than deleting ownership receipts. Disabling `icon_style` through reviewed
setup apply remains a separate way to restore just that control.

### Bring an Omarchy theme

```sh
macarchy theme install --dry-run https://github.com/owner/theme-repository
macarchy theme install https://github.com/owner/theme-repository
```

Installation imports and activates a compatible theme from a public HTTPS
GitHub repository. The dry run previews the conversion first. Macarchy imports
palette data, supported wallpapers, and inert previews—not repository scripts
or application code. Unsupported content is identified in the report.

`theme install` and `theme install --dry-run` also check how well the imported
palette reads. Colors people cannot read are listed as **Unreadable** and weak
spots as **Weak**: text, dim text and accent against the background, text on the
selection, the six terminal hues against the background, a selection or border
that barely shows, hues that look alike, and a background that contradicts the
theme's declared appearance. The check only reports; it never stops an install.
It is ported from Scene's palette check (MIT; see `THIRD_PARTY_NOTICES.md`).

Slack remains a manual import: run `macarchy theme get slack`, then paste the
value under **Slack → Preferences → Appearance → Custom theme → Theme colors →
Import theme**. Slack may map the colors to its own supported palette.

### Choose your screensaver image

By default, Macarchy keeps an image of your chosen wallpaper in the stable folder
**`~/.config/macarchy/screensaver`**. Select that folder in macOS once:

1. Run `macarchy theme screensaver` after activating a theme with a background.
   This prepares the image without changing your desktop or macOS settings.
2. Open **System Settings → Wallpaper → Screen Saver** and choose **Custom**.
3. Under **Other**, select **Photos**, then **Options → Choose Folder**.
4. Press **Command–Shift–G**, enter `~/.config/macarchy/screensaver`, and select
   the folder. Confirm the options, then click **Preview**.

If your image shows black bars on an ultrawide or differently proportioned
display, try **Photos → Style → Ken Burns**, then **Preview**. This native style
pans and zooms the image rather than keeping it still; check the result on each
display. Macarchy preserves the source image's proportions and does not crop it
for a specific monitor or change the native screen saver style for you.

Use **Photos**, not macOS's Automatic option. Theme changes refresh the image
automatically; `macarchy theme screensaver` prepares it explicitly without
changing the desktop. The next Preview picked up image changes in supported-machine
testing. Live repaint of an already-running screensaver is not guaranteed.

To use a different image, open the theme picker, select a theme and preview one
of its backgrounds, then click **Use image as screensaver**. This saves a separate
choice **for that theme** without applying the theme or changing its wallpaper.
Each theme remembers its own choice. **Follow wallpaper** clears that theme's
separate choice and restores the default behavior.

Saved images are retained copies in Macarchy state, independent of package and
Homebrew version paths. They stay selected until you choose again or return to
following the wallpaper, even if the original package image changes. The Photos
folder does not change and needs no reselection.

The equivalent commands are:

```sh
macarchy theme background list kanagawa-wave
macarchy theme screensaver --theme kanagawa-wave --background <background-id>
macarchy theme screensaver --theme kanagawa-wave --follow-wallpaper
```

Omit `--theme` to change the active theme's choice. Saving an inactive theme's
choice leaves the currently exported image unchanged until that theme is active.
Export failures retain the saved choice and report how to retry; they never
silently revert to the wallpaper.

To opt out, choose another screensaver or Photos folder in System Settings.
Macarchy preserves that choice. To return, select Photos and the Macarchy folder
again. Keep personal files out of this generated folder. With a custom
`--state-root`, use `<state-root>/screensaver` instead. Themes without backgrounds
leave the previous desktop wallpaper unchanged; without a saved screensaver image,
they also retain the previous screensaver image.

The native **Control–Command–Q** lock background inherits the desktop wallpaper;
Macarchy does not offer a separate lock image or make locking start the saver.
Authentication, password and idle settings, startup/login, and FileVault remain
untouched. No custom screensaver plugin or additional permission is needed.

### Keep the Mac awake

To keep the idle screensaver and idle lock from starting during a presentation, a
video, or a long-running job, turn on keep-awake. Choose **Toggle keep-awake** in
the action menu, or run:

```sh
macarchy keep-awake on              # Until you turn it off
macarchy keep-awake on --for 90m    # Turns off by itself after 90 minutes
macarchy keep-awake off
macarchy keep-awake toggle
macarchy keep-awake status --json
```

`--for` takes minutes, hours, or both, such as `30m`, `2h`, or `1h30m`, from one
minute up to 24 hours. The menu toggle always turns keep-awake on until you turn it
off, so use the command for a bounded session. Running `on` during a session
replaces that session with the new request. The exception is an unbounded request
while an unbounded session is on, which changes nothing.

A cup icon left of the bar clock shows keep-awake and turns it on or off. While
keep-awake is off, the cup is dimmed, and a click keeps the display awake until you
turn keep-awake off, like the menu toggle. While keep-awake is on, the cup is lit in
the theme's accent color. Hover over it to see when keep-awake ends, and click it to
turn keep-awake off. A bounded session ends on time even when the bar is not running,
and the cup dims within 30 seconds.

Keep-awake runs Apple's `caffeinate -d -i` as one process that Macarchy owns. The
display stays on, and the idle screensaver and idle lock do not start. You can still
lock the screen with **Control–Command–Q**, choose **Sleep**, or close the lid.
Logging out ends the session, and Macarchy does not restart it at login. Macarchy
changes no power settings. It never stops keep-awake sessions that other apps start,
including other `caffeinate` processes.

If keep-awake does not behave as expected, check these points:

- `macarchy keep-awake status` reports Macarchy's session. `pmset -g assertions`
  lists the `caffeinate` assertions that keep the display awake. Other apps can
  hold their own assertions.
- If turning keep-awake off fails, the session stays on and the command reports the
  error. Menu launches show the error in an alert.
- The bar icon is part of the generated bar configuration. After upgrading, use
  **Review & apply configuration** to activate it. Installing the upgrade alone
  does not reload the bar. Removing the clock module also removes the icon.
  Until you apply it, an earlier bar configuration shows the cup only while
  keep-awake is on.
- If the icon shows `!`, its helper failed. SketchyBar's stderr log has the details.

### Show the animated screensaver

The animated screensaver fills every display with text animated in the active
theme's colors. Choose **Start screensaver** in the action menu, or run:

```sh
macarchy saver start
macarchy saver stop
macarchy saver status --json
```

Press any key or move the mouse to dismiss it on every display. Each cycle plays a
different random effect at 30 frames per second. Running `start` while the
screensaver is starting or showing changes nothing.

The animated screensaver is decorative, not a lock, and anyone can dismiss it. It
never locks the Mac, and it starts by itself only when you turn on
[idle activation](#start-the-animated-screensaver-when-idle). Lock the screen with
**Control–Command–Q** when you step away. Macarchy changes no native screensaver,
lock, password or sleep settings, so the
[native screensaver](#choose-your-screensaver-image) keeps working as before.

The screensaver needs Kitty in `/Applications` and the ttfx engine that the
Macarchy release installs. `macarchy saver status` reports both and says how to
install whichever is missing. Source builds do not include ttfx. Each display shows
its own Kitty panel, which does not use your Kitty configuration. `saver stop` and
dismissing the screensaver close only the panels that Macarchy opened, never your
Kitty windows.

By default the screensaver shows the Macarchy banner. To show your own text, save it
in **`~/.config/macarchy/screensaver.txt`**. Use a regular file of at most 64 KiB of
UTF-8 text. Macarchy removes control characters other than newlines and tabs, and
passes the text only to the animation. A symbolic link, a larger or unreadable file,
or a file with no visible text is not used. `start` and `status` then say why, and
the banner is shown instead. With a custom `--state-root`, use
`<state-root>/screensaver.txt`.

If Kitty does not name your displays, the screensaver covers the main display only,
and `start` says so. If a display's panel fails to start, `start` closes the panels
that did start and names the display that failed. Menu launches show the error in an
alert.

#### Start the animated screensaver when idle

Idle activation is off until you turn it on. Then a Macarchy launch agent starts the
animated screensaver after a period without keyboard or mouse input:

```sh
macarchy saver idle on              # After 5 minutes idle
macarchy saver idle on --after 20m  # Or after 20 minutes; run again to change it
macarchy saver idle off
macarchy saver idle toggle          # Off when on, otherwise on after 5 minutes
macarchy saver status
```

`--after` takes minutes, hours, or both, such as `5m`, `30m`, or `1h30m`, from one
minute up to 4 hours. Running `on` while idle activation is on changes nothing
unless you pass a new `--after`. `toggle` turns idle activation off while it is on,
otherwise on after 5 minutes. To use another timeout, run `on --after`. If an earlier
`on` stopped partway, `toggle` finishes it with the timeout that `on` recorded.
**Toggle idle screensaver** in the action menu runs `toggle`.

A screen with sparkles left of the bar clock also turns idle activation on or off.
It is dimmed while idle activation is off and lit in the theme's accent color while
it is on. Hover over it to see the timeout. If the macOS screensaver or display
sleep comes first when a click or the menu turns idle activation on, an alert says
so, because Macarchy's screensaver will not show.

The screensaver starts once per idle period. After you dismiss it, it starts again
only after you use the Mac and then leave it idle for the whole timeout. It does not
start while:

- idle activation is paused;
- keep-awake is on;
- the screen is locked, or another user's session is active;
- the macOS screensaver is running;
- the displays are asleep; or
- the animated screensaver is already showing, for example after **Start
  screensaver**.

If you lock the screen, or the macOS screensaver starts, or the displays sleep while
the animated screensaver shows, Macarchy closes it. When Macarchy cannot tell whether
the screen is locked, it does not start the screensaver.

Macarchy never changes macOS screensaver, lock, password or sleep settings. If the
macOS screensaver or display sleep starts no later than Macarchy's timeout, it comes
first and Macarchy's screensaver does not show. `idle on` and `saver status` warn
about this and name the **System Settings > Lock Screen** setting to change.
`saver status` also says when it cannot read either timer. If the **Start Screen
Saver when inactive** setting has never been saved, macOS may use its own default.
`saver status` then reports the macOS screensaver as not set and cannot warn, so
check that setting if Macarchy's screensaver does not show.

To hold idle starts off without turning idle activation off, pause it. Choose
**Toggle screensaver pause** in the action menu, or run:

```sh
macarchy saver pause
macarchy saver resume
macarchy saver toggle-pause
```

While idle activation is paused, the screen with sparkles changes to a lit pause
icon. Hover over it to see why, and click it to resume. Pausing does not close a
screensaver that is already showing. A pause lasts until you resume or turn idle
activation off.

Like **Start screensaver**, the idle screensaver is decorative, not a lock. Anyone
can dismiss it, and dismissing it never unlocks the Mac. Lock the screen with
**Control–Command–Q** when you step away.

`macarchy saver idle off` removes everything idle activation added: the launch agent
`~/Library/LaunchAgents/io.github.ramtinj95.macarchy.saver-idle.plist` and its
record, `~/.config/macarchy/run/saver-idle.json`. `macarchy setup teardown` does not
remove them, so run `idle off` before teardown. If you remove the launch agent file
yourself, run `idle off` to remove the rest.

If idle activation does not behave as expected, check these points:

- `macarchy saver status` reports whether idle activation is on, loaded and paused,
  its timeout, and the macOS timers that come first.
- The launch agent logs to `~/.config/macarchy/run/saver-idle.stdout.log`. When the
  screensaver fails to start, the log says why, and an alert appears at most once an
  hour for the same failure.
- Macarchy changes or removes the launch agent only while it is exactly the file
  Macarchy wrote. If another file has that name, `idle on`, `idle off`,
  `idle toggle`, `pause` and `resume` stop and say how to remove it. The bar icon
  stays dimmed, and hovering over it shows a warning. Clicking it shows the same
  error in an alert.
- The bar icon is part of the generated bar configuration. After upgrading, use
  **Review & apply configuration** to activate it. Installing the upgrade alone
  does not reload the bar. Removing the clock module also removes the icon.
  Until you apply it, an earlier bar configuration shows only the pause icon, and
  only while idle activation is paused.

### Control the microphone

To change which microphone the Mac uses, choose **Choose microphone** in the action
menu. It lists every microphone with the current default selected. **Choose** makes
your pick the default, and **Cancel** changes nothing. To mute or unmute the default
microphone, choose **Toggle microphone mute**. You can also run:

```sh
macarchy mic list                # * marks the default; shows how each one mutes
macarchy mic select "USB Mic"    # Exact name, or the identity from `mic list --json`
macarchy mic mute
macarchy mic unmute
macarchy mic toggle
macarchy mic status --json
```

Selecting and muting act on the system default microphone only. Apps that choose
their own microphone in their settings keep using it, so muting here does not
silence them. Check an app's own audio settings when it matters. Neither kind of
mute is a privacy guarantee.

Macarchy mutes in one of two ways and always says which:

- **Hardware mute.** When the microphone has its own mute control, Macarchy turns
  it on, for example `Microphone "USB Mic" muted (hardware mute).` Unmuting turns it
  off.
- **Silenced by input level, not a hardware mute.** When the microphone has no mute
  control but its input level can be changed, Macarchy saves the level, sets it to
  zero, and restores the saved level when you unmute. Any app, or the input volume
  in **System Settings** › **Sound**, can raise the level again.

A microphone with neither control is reported as `this microphone has no mute or
input-level control`, and Macarchy changes nothing.

If you raise a silenced level yourself, for example in **System Settings**,
Macarchy treats the microphone as live again. It drops the saved level and never
overwrites your change. Macarchy keeps a saved level for one microphone at a time,
so muting a different microphone first restores the one it silenced.

A microphone icon left of the bar clock shows the default microphone and mutes or
unmutes it, like **Toggle microphone mute**. While the microphone is live, the icon
is dimmed, and a click mutes it. While it is muted, a slashed microphone is lit in
the theme's accent color. Hover over it to see which microphone is muted and how,
hardware mute or silenced by input level. Click it to unmute. When there is no
default microphone, or it has neither control, the icon stays dimmed and the hover
text says why. A click then shows the error in an alert and changes nothing.

If the microphone does not behave as expected, check these points:

- `macarchy mic status` reports the default microphone and whether it is muted.
  `macarchy mic list` shows how each microphone can be muted.
- If an app still hears you while the microphone is muted, the app probably uses
  its own microphone setting rather than the system default.
- If a command reports that a change was accepted but not applied, the microphone
  ignored the request. When this happens partway through silencing by level,
  Macarchy restores the levels it already changed. Menu launches show the error in
  an alert.
- If a change stops partway, so that only some of a microphone's channels are
  muted or silenced, `macarchy mic status` reports it live, because the other
  channels still hear you. Macarchy keeps the saved levels of the channels it left
  at zero. Run `macarchy mic unmute` to finish restoring them, or `macarchy mic mute`
  to mute every channel.
- If you disconnect a silenced microphone, Macarchy keeps its saved level. After you
  reconnect it, unmuting restores that level while it is the default. If you mute
  another microphone while the first is still disconnected, the saved level is
  replaced, and you must raise the reconnected microphone's level yourself in
  **System Settings**.
- The saved level is stored in `~/.config/macarchy/run/microphone-silence.json`.
  Macarchy ignores this file if it is damaged, and then you must raise the level
  yourself.
- The bar icon is part of the generated bar configuration. After upgrading, use
  **Review & apply configuration** to activate it. Installing the upgrade alone
  does not reload the bar. Removing the clock module also removes the icon.
  Until you apply it, an earlier bar configuration shows the microphone only while
  it is muted.
- If the icon shows `!`, its helper failed. SketchyBar's stderr log has the details.

## Make it yours

The default portable profile is `~/.config/macarchy/profile.toml`. Omitted
settings inherit Macarchy's defaults. For example:

```toml
schema_version = 1

[kitty]
font_size = 15
background_opacity = 0.92

[yabai]
window_gap = 8

[focus_ring]
provider = "disabled"

[presets]
herdr = true

[keybindings]
override = "keybindings.skhdrc"
```

The optional Herdr preset requires Herdr 0.8.2 or newer. Imported palettes include
sidebar, focused-row and selection backgrounds; built-in mappings retain Herdr's
native theme colors. After upgrading Macarchy, select the theme again to regenerate
its palette and live-reload Herdr. Installation alone does not activate a theme.

### Focus-ring thickness

```toml
[focus_ring]
provider = "lean" # opt-in; "borders" is still the default
width = 5         # visible thickness in points; finite numeric 1–5, including fractions
```

Lean draws the whole stroke outside the focused window, with its inner edge
following the window's rounded corner. The 5 pt maximum fits the default yabai
window gap; smaller custom gaps or display edges may still occlude the ring.
JankyBorders receives twice this value as its native `width`, because half of its
centred stroke is hidden beneath the window. No permission change is needed.

After editing the default profile, review `macarchy environment plan`, then run
`macarchy environment apply` and `macarchy environment doctor`. Add
`--profile /path/to/profile.toml` to each for a custom profile. Machine-profile
layering uses `macarchy setup plan` / `macarchy setup apply` as usual.
Merely editing the profile does not change the ring. Apply publishes the existing
environment generation; lean observes it on its 0.25 s palette check and resizes
in place without restarting. Borders uses its existing live appearance request.
Old helper executables are repaired through the existing apply/upgrade path.
Preview uses the applied width, or 5 pt when no width artifact exists yet; it
does not read unapplied profile edits. Invalid widths fail rather than clamp.

Put `keybindings.skhdrc` beside this profile to replace or add selected bindings:

```text
alt - j : yabai -m window --focus recent
```

Relative override paths resolve beside the profile. You can disable a role
with `provider = "disabled"` in its section: `desktop`, `top_bar`, `focus_ring`,
`terminal`, `shell`, `prompt`, `history`, or `editor`. An optional
`~/.config/macarchy/machine.toml` supplies machine-only overrides.

Review and apply your choices:

```sh
macarchy setup plan --profile ./profile.toml
macarchy setup apply --profile ./profile.toml
macarchy setup doctor --profile ./profile.toml
```

Apply does not implicitly approve the plan. If packages are missing, supply
`--approve-packages 'digest-from-plan'`. Existing configuration may also require
the plan's `--yabai-adopt`, `--keybindings-adopt`, `--sketchybar-adopt`, or
`--environment-adopt` approvals; `macarchy setup apply --help` lists the options.
Selected native preference changes require `--approve-preferences 'digest-from-plan'`.
Review fresh evidence on each Mac rather than copying approval values.

Edit your profile and native inputs, not generated application files. Keep those
inputs in dotfiles; do not sync the whole `~/.config/macarchy` directory, which
also contains machine-local state and backups. Merely editing a profile does
not start services or change running applications.

### Writable starter files

Native-source fields accept absolute paths or paths relative to the profile that
declares them, including personal symlinks. Each may explicitly select its own
standard application path, but not generated state or another provider's entry.
Tilde/environment expansion
is not supported. Copied inputs and legacy hooks still stay beside their profile.

For a new native configuration, preview an absent-only starter:

```sh
macarchy environment seed-configuration zsh --destination ~/.zshrc
macarchy environment seed-configuration kitty --destination ~/.config/kitty/kitty.conf
macarchy environment seed-configuration neovim --destination ~/.config/nvim
macarchy environment seed-configuration atuin --destination ~/.config/atuin/config.toml
macarchy environment seed-configuration starship --destination ~/.config/starship.toml
```

Repeat the chosen command with its exact `--approve` digest to create the file.
The parent directory must already exist. Existing files, directories and links
are never replaced. zsh and Kitty starters explicitly load live curated defaults;
remove that include to own all initialization yourself. Neovim, Atuin and
Starship copy shipped behavior once. Neovim seeds a directory with four narrow
theme links and downloads no plugins. Starship requires an active theme for its
initial reserved palette. Set `configuration` for zsh/Kitty or
`native_configuration` for the other tools, then review environment plan/apply
to connect it. Seeding alone changes neither the active configuration nor your
profile, and does not migrate existing personal behavior. Existing owned native
targets require the corresponding reviewed `migrate-* --source` cutover.

The first connection of an unchanged curated Neovim starter at `~/.config/nvim`
previews plugin preparation before theme verification. It uses a temporary config
copy and a 180-second limit to download/build and verify the locked plugins,
without rewriting your files or lock. Plugin/cache changes survive rollback;
an unchanged, unconnected starter can be retried. Edited or external native
configurations and already-connected native setups manage plugins themselves;
ordinary reapply never restores the starter's plugin graph.

### Finding the user-owned configuration

```sh
macarchy environment configuration-source neovim --json
macarchy environment configuration-source zsh --profile /path/to/profile.toml
```

This read-only lookup uses the effective portable/machine profile and existing
native ownership receipts. It reports the declared path, resolved personal link
target and editing status; it never substitutes a generated file. Missing sources,
drift, source conflicts and required native setup return a nonzero exit status.
It opens no editor, evaluates no user configuration and applies no changes.
An editable profile input is not proof that pending connection changes are active.

### User-owned standard configuration

Fresh guided setup uses `~/.zshrc`, `~/.config/kitty/kitty.conf`,
`~/.config/atuin/config.toml`, `~/.config/starship.toml` and `~/.config/nvim/`.
These are personal files or deliberately chosen dotfile links, not mandatory
wrappers. Normal apply and updates preserve them. Teardown also preserves
absent-only starters and externally connected sources; for a guided, explicitly
approved replacement it instead [restores the original and backs up the current
starter](#existing-configuration-and-backups). Macarchy maintains
only declared defaults and theme integration; arbitrary personal behavior is not
a convergence guarantee. Includes into Macarchy state become inactive after
teardown and may need deliberate removal from personal configuration.

For a profile in `~/.config/macarchy`, explicit standard sources look like:

```toml
[zsh]
configuration = "../../.zshrc"
[kitty]
configuration = "../kitty/kitty.conf"
[atuin]
native_configuration = "../atuin/config.toml"
[starship]
native_configuration = "../starship.toml"
[neovim]
native_configuration = "../nvim"
```

Keep these declarations when reapplying. Existing managed installations do not
switch merely because a profile path changed. First prepare your personal source
and review one scoped migration, for example:

```sh
macarchy environment migrate-standard kitty --source /absolute/dotfiles/kitty/kitty.conf
macarchy environment migrate-standard kitty --source /absolute/dotfiles/kitty/kitty.conf --approve 'digest-from-preview'
```

The same command accepts `zsh`, `atuin`, `starship` and `neovim`. zsh must own its
initialization; Kitty must end with exactly one canonical theme include described
below. Atuin and Starship must already select their reserved themes/palettes.
Neovim must already have its four theme links. Migration does not edit or merge
these personal files. Review any preparatory edits separately.

For the four files, migration replaces only the managed public entry with a
user-owned link; Kitty links its containing directory. Original dotfile link
spelling is preserved when it selects the chosen source. Neovim instead moves
the complete ordinary writable source directory to `~/.config/nvim` on the same
volume, preserving user files, plugins and lockfile without copying or downloading.
For an existing `nvim-native` tree, pass that directory as `--source`.

The preview identifies any retained original backup; it remains untouched and
is not automatically restored by later teardown. Update explicit profile sources
to the standard paths before reapply. Migration restarts no provider; open fresh
shells, reload Kitty or restart Neovim deliberately. Interrupted migrations use
the existing environment recovery path and never run unrelated providers.
Standard-path ownership requires a compatible CLI; older versions reject its
schema rather than overwrite personal files.

The older sibling-seeding and external-source commands below remain supported
for users deliberately keeping those layouts; they are not the new default.

### Live zsh configuration

To keep shell behavior in a writable file beside your profile:

```toml
[zsh]
configuration = "shell/personal.zsh"
```

For an external source, Macarchy manages only the `~/.zshrc` connection. It sources your
file on each new shell; apply, updates and teardown never rewrite that file.
Alternatively, explicitly select `~/.zshrc` itself as user-owned standard
configuration, using an absolute or profile-relative path. Sources must resolve
to a regular file outside Macarchy state. Dotfile symlinks remain user-owned.
Choose this mode or the legacy copied `zsh.hook`, not both.

Your source controls initialization order. To opt into the live curated shell
defaults (including selected Starship/Atuin initialization), add this once:

```zsh
source "$HOME/.config/macarchy/environment/current/zsh/defaults.zsh" || return 1
# Personal paths, aliases and overrides follow here.
```

Adjust the path for a custom state root. External wrappers also expose this path
as `MACARCHY_ZSH_DEFAULTS`; a standard file does not need that wrapper variable.
Do not also initialize those tools in your personal source. Alternatively,
own initialization yourself and omit the defaults include. The existing
environment plan/apply approval and teardown workflow manages the connection;
no personal files are automatically migrated. Status verifies shell startup,
not arbitrary personal behavior. Changes affect new shells.

### Live Kitty configuration

```toml
[kitty]
configuration = "kitty/kitty.conf"
```

An external source preserves its relative includes. Use it instead of the legacy
copied `kitty.override`. The external wrapper adds only the final theme include;
it does not silently layer its behavior underneath
your complete setup. To inherit curated defaults, explicitly include
`~/.config/macarchy/environment/current/kitty/defaults.conf` at the beginning
of your file (adjust for a custom state root), then add personal overrides.

Alternatively, select `~/.config/kitty/kitty.conf` itself as user-owned standard
configuration. End that file with exactly one
`include /absolute/home/.config/macarchy/state/adapters/kitty.conf` directive,
using your actual home and state root. No behavior wrapper is installed in this
mode. Keep external sources outside `~/.config/kitty`; all sources stay outside
Macarchy state. Reapply preserves personal files and dotfile symlinks. Teardown
keeps externally connected sources; approved guided replacements instead follow
the [backup-and-restore lifecycle](#existing-configuration-and-backups).
Edits take effect on Kitty configuration reload. Paths may contain
spaces but not `$` expansion or control characters. Native includes are trusted
user configuration, not a sandbox; plan/status validate the connected file and
owned theme seam, not arbitrary nested includes or behavior.

Macarchy's Kitty theme sets every color Kitty's bundled themes set, including the
256-color palette, so no color from an earlier theme remains. Kitty applies
`light-theme.auto.conf`, `dark-theme.auto.conf` or `no-preference-theme.auto.conf`
over every configured color, and colors set after the theme include win over it.
`macarchy theme set` and `macarchy theme status` report each such file or line with
the colors it sets; Macarchy never edits them. Delete or rename them to see the theme.

### Ghostty theme consumer

Ghostty is opt-in and theming-only: install `/Applications/Ghostty.app` yourself,
then add this to your profile and run `macarchy setup plan` / `macarchy setup apply`:

```toml
[presets]
ghostty = true
```

Review and approve adoption when setup requests it. Macarchy appends one line,
`config-file = ?"<absolute Macarchy root>/state/adapters/ghostty.conf"`, to the
last existing file in Ghostty's load order: `$XDG_CONFIG_HOME/ghostty/config`,
`config.ghostty` beside it, then `~/Library/Application Support/com.mitchellh.ghostty/config`
and `config.ghostty` beside that. Ghostty versions before 1.3.0 read only the
extensionless `config` files; Macarchy selects from those and reports existing
`config.ghostty` files as ignored. XDG defaults to `~/.config`; if none exists,
Macarchy creates the XDG `ghostty/config`. Adoption requires an ordinary file
within your home, not a dotfile symlink. GUI-launched Ghostty uses launchd's
environment, which can differ from a shell-only `XDG_CONFIG_HOME`.

The stable bridge is an ordinary Macarchy-owned state file, atomically refreshed
on reconciliation. Themes activated before Ghostty support are rendered from their
validated active palette; no theme re-selection is needed. Unreleased development
installs with the old `current/generated` include must disable or tear down Ghostty,
then re-enable it; Macarchy reports that owned line as outdated rather than rewriting it.

The generated theme supplies the 16 ANSI colors, background, foreground, cursor,
selection and split divider. Ghostty 1.2.0 and newer reload through SIGUSR2,
sent individually only to verified GUI processes from the same app bundle used
for the version probe; unrelated same-name programs and CLI invocations are excluded.
The owned config must remain an ordinary file with no symlink ancestors.
On a downgrade that stops reading the owned file, disable the preset to restore
it before adopting a supported file. Unknown versions fail explicitly;
older running versions report `restart_required` with the manual reload shortcut
**⌘⇧,**. Macarchy never restarts Ghostty; a stopped app uses the theme next launch.
Use Ghostty's `+show-config` command to inspect its effective colors.

Includes load after all main files, so ordinary user color lines do not override
Macarchy. Includes loaded later can, including nested includes queued by earlier
files. Theme set and reconcile report those sources and color keys without editing
them. Theme status shows the last reconciliation result; after an external config
edit, run `macarchy reconcile` to refresh it.
Inspection is bounded to 128 includes and 4 MiB; missing optional includes are
skipped, while unreadable sources, queue resets and inspection limits are visible.
Command-line configuration overrides are outside this default-file inspection.

Setting `ghostty = false` and applying, or tearing down, removes the bridge and owned
line and restores the original file byte-for-byte if it is otherwise unchanged.
A file created by Macarchy is deleted only while it contains nothing else.
Unrelated later user edits survive; an edited, moved or removed owned line is
reported as drift and blocks teardown rather than overwriting the file.

### VS Code-family theme consumers

Install the editor yourself in `/Applications`, then enable only the editors you use:

```toml
[presets]
vscode = true
cursor = false
vscodium = false
windsurf = false
```

Run `macarchy setup plan`, review the settings adoption, then `macarchy setup apply`
with the requested adoption digest. These presets are off by default and theme-only:
they do not install editors, select an editor role, or change fonts and keybindings.

Macarchy uses each app's **bundled CLI**, never a `code` command found on PATH:

| Preset | Application | Bundled CLI (`Contents/Resources/app/bin/`) | Settings under `~/Library/Application Support/` |
| --- | --- | --- | --- |
| `vscode` | Visual Studio Code.app | `code` | `Code/User/settings.json` |
| `cursor` | Cursor.app | `code` | `Cursor/User/settings.json` |
| `vscodium` | VSCodium.app | `codium` | `VSCodium/User/settings.json` |
| `windsurf` | Devin.app | `devin-desktop` | `Devin/User/settings.json` |
| `windsurf` (legacy) | Windsurf.app | `windsurf` | `Windsurf/User/settings.json` |

Windsurf is now **Windsurf (Devin Desktop)**. Inspection names the selected app.
Each app is paired only with its own CLI and settings directory. Having both Devin
and legacy Windsurf installed blocks adoption rather than silently choosing one.
An app without its bundled CLI is a missing prerequisite, reported with that path.

The generated `macarchy.macarchy-theme` extension contributes one **Macarchy** theme:
workbench surfaces, semantic colors, terminal ANSI16 and a minimal syntax palette.
Its version derives from its palette content; reconciliation installs a VSIX only
when the editor reports a different installed version. No Marketplace download or
additional packaging dependency is needed. Existing unrecorded extensions with this
identifier block adoption—even if their display name is Macarchy.

Macarchy owns only `workbench.colorTheme` in the default-profile JSONC file. If
`window.autoDetectColorScheme` is already `true`, it instead sets **both**
`workbench.preferredDarkColorTheme` and `workbench.preferredLightColorTheme` to
`Macarchy`: there is one active palette, not a light/dark pair. Changing auto-detection
after adoption reports drift; disable the preset and re-adopt to change this choice.
Comments, trailing commas and unrelated settings are preserved. Teardown restores
original member bytes (or removes inserted members), then uninstalls the owned
extension. Failed uninstall retains recoverable ownership for retry.

**Repaint boundary:** on VS Code **1.139.1**, first adoption repainted live, but
later extension-version updates required the user's **Developer: Reload Window**.
Changing the theme setting away and back did not refresh the updated palette.
Macarchy reports this manual boundary and never reloads or restarts the editor.
Cursor, VSCodium and Windsurf/Devin were not GUI-qualified; their conservative
boundary remains Reload Window or next launch, not a live-repaint promise.
Non-default `User/profiles/*/settings.json` files are reported but not adopted.
Workspace settings, color customizations and non-default profiles can override the
theme; Macarchy does not rewrite them. Missing apps, CLI failures and owned-member
drift are visible failures, not silent fallback to another editor.

### Zed theme consumer

Install `/Applications/Zed.app` (0.122.2 or newer), then opt in and review setup:

```toml
[presets]
zed = true
```

Run `macarchy setup plan`, then `macarchy setup apply`, approving adoption when
requested. Macarchy owns only the top-level `theme` member in
`~/.config/zed/settings.json` and the regular file `~/.config/zed/themes/macarchy.json`.
Both paths must be ordinary, not symlinked. A pre-existing unowned `macarchy.json`
blocks setup; move it aside yourself first. Macarchy does not install Zed or change
its keybindings, editor role, extensions, or other settings.

The selector becomes `"theme": "Macarchy"`, whether its original value was a string
or a `{mode, light, dark}` object. One Macarchy theme has one appearance, so a string
selects the same look as assigning both sides of that object. Comments outside
the owned member, trailing commas and unrelated settings survive. The generated family supplies editor/UI,
syntax and terminal ANSI colors. Zed watches both files and reloads live; Macarchy
atomically replaces the theme file on each reconcile and never restarts Zed.

On macOS, Zed uses `~/.config/zed`, not `XDG_CONFIG_HOME`. A Zed instance launched
with a custom data directory is outside this default-path integration. Project
`.zed/settings.json` overrides are not scanned or changed. After external edits,
run `macarchy reconcile zed` for fresh drift reporting; status retains the previous
reconciliation result.

Set `zed = false` and apply, or tear down, to restore the original theme member
byte-for-byte, remove an inserted member, or delete settings created by Macarchy
if no unrelated members were added. Teardown removes the owned theme family and
only directories Macarchy created that remain empty. A changed owned member or
family is drift and blocks replacement/removal rather than overwriting your work.

### Alacritty theme consumer

Install `/Applications/Alacritty.app` (0.14.0 or newer).

The Homebrew Alacritty cask is disabled for failing macOS Gatekeeper checks
(since 2026-09-01). Official downloads are available from
[Alacritty's GitHub releases](https://github.com/alacritty/alacritty/releases).
Macarchy does not install or approve the app. Discovery and the version check
use `/Applications/Alacritty.app/Contents/MacOS/alacritty`, regardless of how the
app was installed; other app locations are not currently supported.

Then opt in:

```toml
[presets]
alacritty = true
```

Run `macarchy setup plan`, review the adoption evidence, then `macarchy setup apply`
with the requested approval. Macarchy only themes Alacritty: it does not install it,
select it as your terminal, or manage fonts, keybindings, or other behavior.

Macarchy appends one absolute string **last** in `[general] import`. The imported
file is `<Macarchy root>/state/adapters/alacritty.toml`, an ordinary, atomically
replaced file outside the generation's `current` symlink. It supplies the terminal
background, foreground, cursor, selection, and 16 ANSI colors.

Configuration discovery follows Alacritty's default search: the XDG config home
and XDG config directories for `alacritty/alacritty.toml`, then those directories
for `alacritty.toml`, followed by `~/.config/alacritty/alacritty.toml`,
`~/.alacritty.toml`, and `/etc/alacritty/alacritty.toml`. XDG defaults are
`~/.config` and `/etc/xdg`. If nothing exists, Macarchy creates
`$XDG_CONFIG_HOME/alacritty/alacritty.toml` (or its `~/.config` default).
The winning file must be an ordinary, nonsymlinked file within your selected home;
Macarchy never edits system configuration. GUI launchd and shell XDG environments
can differ. Command-line configuration overrides are outside this inspection.

Existing comments and other settings are preserved. Dotted `general.import`,
inline `general = {...}`, non-string import arrays, and deprecated top-level
`import` require manual conversion to a `[general]` table first. If only a legacy
YAML file exists, run `alacritty migrate` before adoption; Macarchy will not create
a TOML file that silently shadows it.

Macarchy records when the import and bridge were first published. While any
running Alacritty process predates that connection, reconciliation and review
keep the next-launch qualification: reopen Alacritty once to establish its
theme-file watcher. Repeated reconciliation does not clear it. When no such
process remains (or none runs), later switches use automatic config reload,
without signals or forced restarts. When the effective `live_config_reload` is
false (including legacy or imported settings), reconciliation reports
`restart_required` with a `next_invocation` explanation instead of claiming repaint.
Review and dry-run use the same effective reload and reopen checks, read-only.
On Alacritty 0.17.0 in a macOS 26 guest, adoption repainted once but a subsequent
switch did not reload until the app was reopened. After that one-time reopen,
two theme switches repainted the same process and matched runtime color readback.

The main file's color settings override every import. A user import appended
after Macarchy can also override it. Inspection and reconciliation name those
files and color keys without changing them; after external edits, run
`macarchy reconcile` to refresh the receipt shown by `theme status`.

Disable the preset and apply, or tear down, to remove the owned element and the
generated bridge and connection timestamp. Otherwise-unchanged configuration is restored byte-for-byte;
unrelated later content remains. An edited, moved, duplicated or missing owned
element/separator is drift and blocks restoration rather than overwriting it.
If Macarchy introduced the `[general]` table and you later add settings beneath
it, theme updates still work, but teardown requires separating those settings
first: removing the owned table header would otherwise change their meaning.

### Writable Atuin configuration

To preserve the active Atuin settings as a writable native file:

```sh
macarchy environment migrate-atuin
macarchy environment migrate-atuin --approve 'digest-from-preview'
```

This seeds `~/.config/atuin-native.toml` once and reconnects
`~/.config/atuin/config.toml`. Edit that native configuration directly; profile
behavior options are seed-only after migration. Keep `[theme] name =
"macarchy-current"` to use the separately managed theme file. Edits affect fresh
Atuin invocations. Apply and theme changes preserve behavior; a changed selector
is reported as drift, never silently rewritten. History, sync and daemon state
are untouched. Existing destinations are never replaced, and teardown retains
the native file while restoring the original public entry. Use a compatible
Macarchy release before migrating; older versions reject this ownership mode.

To connect an existing native file on a new installation, declare its
profile-relative path instead of copied Atuin options:

```toml
[atuin]
native_configuration = "dotfiles/atuin.toml"
```

The file must already select `macarchy-current`. Symlinked dotfile sources are
supported; sources inside Macarchy state or managed provider entries are not.
The reviewed environment apply connects it without copying or rewriting behavior.
Do not combine this field with `atuin.configuration` or Atuin behavior options.

For an existing owned installation, reconnect explicitly before applying the
changed profile:

```sh
macarchy environment migrate-atuin --source /absolute/path/to/dotfiles/atuin.toml
macarchy environment migrate-atuin --source /absolute/path/to/dotfiles/atuin.toml --approve 'digest-from-preview'
```

This changes only Atuin's public connection and preserves both old and new
native files. The receipt retains the selected source when no profile source
is declared; a conflicting declared source blocks apply pending reviewed cutover.

### Writable Starship configuration

Starship uses a writable whole-file seed, not a simulated include:

```sh
macarchy environment migrate-starship
macarchy environment migrate-starship --approve 'digest-from-preview'
```

This seeds the active behavior and palette at `~/.config/starship-native.toml`
and switches only the owned public configuration link. An active theme is
required. Existing destinations are never replaced. Edit the native file;
fresh prompts read changes directly, and reapply preserves personal settings.
Profile behavior becomes seed-only after migration.

Macarchy requires `palette = "macarchy_current"` and manages only the seven
colors in `[palettes.macarchy_current]`. Other palettes, modules, comments and
format strings remain personal. Changed selection or unfamiliar reserved-table
syntax is reported as drift, not silently rewritten. A concurrent edit or
ambiguous publication retains displaced data beside the file as
`.starship-native.toml.macarchy-palette`; inspect both files before retrying.
Teardown preserves the native file. Use a compatible release before migrating.

A prepared dotfiles source may instead declare:

```toml
[starship]
native_configuration = "starship/starship.toml"
```

The profile-relative file must already select the reserved palette and contain
its seven color assignments. It cannot be combined with `starship.behavior`.
First reviewed apply connects it directly; existing installations use
`macarchy environment migrate-starship --source /absolute/source.toml`, then
repeat with the preview's `--approve` digest. Source symlinks are preserved;
palette reconciliation updates the resolved file, never the link. Neither apply
nor migration copies personal behavior. Sources within managed entries or
Macarchy state are rejected. Publication residue uses the source filename:
`.<filename>.macarchy-palette`.

### Writable Neovim configuration

The original managed Neovim configuration is immutable. Lazy's install, update,
sync and restore commands write `lazy-lock.json`, so they conflict with that
layout. To keep the **currently active setup** but make it editable, review:

```sh
macarchy environment migrate-neovim
macarchy environment migrate-neovim --approve 'digest-from-preview'
```

The migration seeds `~/.config/nvim-native` once and points `~/.config/nvim` to
it. It preserves the old dotfiles configuration and does not download plugins.
Restart Neovim afterward. Edit the writable configuration through `~/.config/nvim`;
Lazy owns its lockfile. Four reserved theme files remain linked to Macarchy.
Environment reapply updates those theme files, not your behavior or plugin lock.
The generated Neovim behavior remains a seed, not a continuously merged default.

Migration is explicit, not automatic on install or update. An existing destination
is never overwritten. Teardown restores the original entry and retains
`nvim-native` with your edits; its managed theme links are inactive after teardown.
Use a Macarchy version supporting this command before migrating—older versions
cannot manage the new ownership target. Reconnecting a retained native tree after
teardown requires a separately reviewed action, not an automatic reseed.

To connect a prepared native tree (including a retained one), declare a
profile-relative source:

```toml
[neovim]
native_configuration = "nvim"
```

This is exclusive with the older copied `neovim.configuration` input. The
directory must be writable, contain readable `init.lua`, and have a writable
ordinary `lazy-lock.json` if present. These four reserved paths must already be
symlinks to their matching files under
`~/.config/macarchy/environment/current/neovim/` (or your selected state root):

- `colors/macarchy-imported.lua`
- `lua/config/macarchy-theme.lua`
- `lua/macarchy/current.lua`
- `lua/plugins/colorscheme.lua`

First reviewed apply connects that tree without copying Lua or restoring
plugins. Existing ownership requires
`macarchy environment migrate-neovim --source /absolute/native-directory`,
then the same command with the preview's `--approve` digest. This cutover changes
only the public link; prepare conflicting theme paths deliberately rather than
expecting migration to overwrite them. Root source symlinks are preserved.
Sources inside managed entries/state, or containing those entries, are rejected.
Native Lua must load the theme integration through its plugin configuration;
arbitrary plugin behavior is not a convergence guarantee. Restart Neovim after
changing the connection.

GitHub port-443 timeouts are a separate connectivity problem. Logs are normally
under `~/.local/state/nvim/` (`nvim.log`, `lsp.log`, `mason.log`); Lazy task failures
are best inspected in the still-open `:Lazy` session or `:messages` / `:Noice history`.

### SketchyBar modules

The default bar includes Apple menu, Spaces, adaptive calendar, battery, volume
and output-device controls, Wi-Fi traffic/details, CPU/memory, media, and native
menu-bar coordination. Palette colors remain managed by the active Macarchy theme.

Use positioned module arrays to enable, omit, or reorder individual modules:

```toml
[sketchybar]
left = ["spaces"]
center = []
right = ["clock", "volume", "cpu", "memory"]
```

Omitted arrays inherit defaults; empty arrays hide that position's modules.
A module may appear only once. An inherited clock moves to center when an
external display is online, otherwise compact right. Explicitly placing `clock`
fixes its position unless you set `automatic_clock = true` in `[sketchybar]`.
This enables monitor-dependent placement without changing your module arrays
(for example, when omitting media). `false` fixes the array position; omission
preserves the inherited-versus-explicit behavior. Click the clock for a
four-second ISO-week preview. The clock module also places up to four indicators
beside the clock. The circular arrow on its right appears when a newer Macarchy
release is known. On its left, three icons are always shown and turn their feature
on or off when clicked: a cup for keep-awake, a microphone for muting the default
microphone, and a screen with sparkles for idle activation of the animated
screensaver. Each icon is dimmed in the theme's muted color while its feature is off
and lit in the accent color while it is on. See
[Keep the Mac awake](#keep-the-mac-awake),
[Control the microphone](#control-the-microphone) and
[Start the animated screensaver when idle](#start-the-animated-screensaver-when-idle).

Volume supports scrolling (Ctrl for fine steps), a slider, safe output-device
selection, and right-click Sound settings. Wi-Fi never requests Location access:
its network-name row explicitly reports privacy restriction. Media requires
Homebrew `nowplaying-cli`; its private MediaRemote code runs outside Macarchy.

`apple` uses the separately packaged `macarchy-menu` executable. Enable its
Accessibility permission manually if required; `macarchy-menu --check` only checks
readiness, never prompts or grants permission. Private SkyLight use is confined
to that helper. Check permission again after upgrades and in the bar's launch
context; a successful terminal check does not guarantee another process context.

`toggle` coordinates the native auto-hidden menu bar with the managed bar using
public mouse-position polling. It does not change macOS preferences, require new
permissions, or launch the external `sketchybar-toggle` daemon. Stop an existing
personal toggle before adopting this module, or omit `toggle`. Macarchy refuses
that conflict rather than killing another process. Its owned process exits on
configuration replacement or bar shutdown; status detects a dead/stale helper.
SketchyBar's own timer and display/wake events relaunch a missing helper, even
while the bar is hidden. A nonblocking ownership lock prevents duplicate workers.
Failures remain visible on the bar and in SketchyBar's service stderr log;
recovery needs no separate daemon or whole-bar reload.

### Spicetify prerequisites and interrupted setup

The optional `presets.spicetify` integration refreshes an **already initialized**
Spicetify installation and restarts Spotify only if it was already running,
including when restoring configuration. Restart completion is verified and
failures remain visible. Its `config-xpui.ini` must
contain an explicit absolute `spotify_path` pointing to an unpacked, writable
Spotify application. Setup checks this before activating a theme or changing the
desktop. Installing Spotify and `spicetify-cli` alone does not initialize it;
Spicetify backup, apply, and restore remain manual operations.

Recover an interrupted setup without starting a new apply:

```sh
macarchy setup recover
```

If an interrupted apply is already rolling back to the original Spicetify
configuration, but Spotify cannot be refreshed, you may explicitly accept
unverified Spotify runtime restoration:

```sh
macarchy setup recover --acknowledge-unverified-spicetify
```

This restores recorded configuration ownership and continues the existing
desktop/theme rollback. It does **not** repair Spotify or claim its runtime was
restored. A persistent **UNVERIFIED** warning remains in plan/status/doctor until
a later verified Spicetify refresh. It cannot bypass restoration of previously
managed Spicetify, ownership drift, or a mismatched recovery context. Use the same
state root and consumer-path options as the interrupted command; never delete
transaction files to bypass recovery.

After recovery, set `spicetify = false` in `[presets]` to defer the integration,
then review `macarchy setup plan` and obtain fresh approvals before applying.
Changing the profile alone does not recover an interrupted transaction.

### Opt into macOS preferences

Native preferences are **off by default**, including in guided setup. Currently
supported on macOS 26: Dock autohide and Finder filename extensions. Add only
the controls you want to manage:

```toml
[macos_preferences]
enabled = true
dock_autohide = true
finder_show_extensions = true
```

Unified setup previews these changes and requires their separate approval before
any setup mutation. To manage just this module:

```sh
macarchy preferences plan
macarchy preferences apply --approve 'digest-from-plan'
macarchy preferences status
macarchy preferences teardown --dry-run
macarchy preferences teardown
```

Only declared controls are owned. Removing a control or disabling the module
restores its original value on the next approved apply. Teardown does the same;
external changes block restoration rather than being overwritten. `preferences
doctor` diagnoses drift and unavailable access. Recovery instructions are explicit
when an interrupted OS write may still be running.

Changes take effect without restart or logout. Inspection may start Apple's
System Events helper; Finder must already be running. Unsupported macOS versions
or missing Automation access block visibly—Macarchy never prompts for or grants
access. Keep other preference editors idle during apply/recovery. A custom
`--state-root` relocates receipts, **not** the current user's native preferences.

### Choose your packages

The [optional catalog](../Environment/Brewfile) lists package-only extras, off by
default. The default `core` baseline includes only selected components' requirements
and explicit personal additions. Existing unselected software is not removed.
Add a personal Brewfile beside
your profile and reference it:

```toml
[packages]
brewfile = "Brewfile"
exclude_casks = ["spotify"]
```

```ruby
# Brewfile
brew "just"
cask "visual-studio-code"
```

Personal Brewfiles accept literal `brew`, `cask`, and `tap` declarations, not
arbitrary Ruby, hooks, or package options. An explicit `baseline = "standard"`
opts into the entire catalog. `baseline = "personal"` requires your own manifest
and never loads catalog extras. Both retain selected-provider requirements.
Omitting the baseline uses `core`, including in older profiles; explicit package
choices are preserved. Exclusions do not uninstall software.

For a named addition without applying the rest of your setup:

```sh
macarchy setup add-packages formula:just
macarchy setup add-packages formula:just --approve 'digest-from-preview'
```

The first command previews; the approved command saves your declaration, then
installs a missing package or records adoption of an installed one. Use
`--machine-only` for a local addition. Homebrew remains the package manager;
Macarchy does not yet provide managed-package upgrades or removal.

## Updates, diagnostics, and removal

```sh
macarchy update check   # Check for a stable release
macarchy update         # Upgrade only Macarchy through Homebrew
macarchy setup doctor  # Diagnose the configured environment
macarchy doctor        # Diagnose the active theme and integrations
macarchy reconcile     # Retry theme integration with installed consumers
```

Self-update requires a stable Homebrew installation. Set
`MACARCHY_DISABLE_UPDATE_CHECKS=1` to disable automatic release checks; explicit
`update check` remains available. Many inspection commands offer `--json`;
check `--help` for each command's options.

Diagnostics distinguish missing prerequisites, external configuration, drift,
manual work, and restart requirements. If an operation is interrupted, follow
its reported recovery instructions rather than deleting state or forcing a
replacement. Redact local paths and configured commands before sharing reports.

If a reboot makes a retained SketchyBar, yabai, or skhd original fail ownership
inspection, do not edit receipts or re-adopt the provider. New adoptions record
a persistent volume UUID and inode instead of relying on a mount-time device
number. Older ownership records can be explicitly reviewed and migrated:

```sh
macarchy desktop migrate-ownership sketchybar --json
macarchy desktop migrate-ownership sketchybar --approve 'digest-from-preview'
```

Use `yabai` or `skhd` to review those providers separately. This command handles
the canonical `~/.config/macarchy` installation. Without `--approve` it is
read-only. Review the retained path, inode, observed volume UUID, and warning:
legacy records cannot prove their historical volume UUID. Approval binds the
otherwise matching surviving original to the observed volume. Other drift,
stale consent, or pending provider/setup transactions block migration.
Only the ownership record changes; originals, generated configuration, and
services remain untouched. Applying configuration updates is a separate review.

The same reboot-stable identity applies to an adopted Herdr directory symlink.
If theme switching reports `Herdr directory symlink` ownership drift after a
reboot, review the Herdr-specific migration rather than changing your dotfiles:

```sh
macarchy environment migrate-ownership herdr --json
macarchy environment migrate-ownership herdr --approve 'digest-from-preview'
```

Review its path, inode, observed volume UUID and historical-identity warning.
It requires the link target, permissions, metadata, and managed theme surface
to still match; a changed link, stale approval or pending transaction blocks it.
Approval adds only the persistent identity to the existing ownership record.
It does not change Herdr configuration, restart applications or activate a theme.
Repeat the theme selection after migration. New Herdr adoptions record the
stable identity immediately and need no migration after a reboot.

To undo unified setup, preview the restoration first:

```sh
macarchy setup teardown --dry-run
macarchy setup teardown
```

Teardown reverses recorded configuration changes and preserves unrelated data
and installed packages. Approved guided zsh/Kitty/Neovim replacements restore
originals, including exact dotfile symlinks without touching their targets;
current starters and edits are retained in sibling backups. Original backups
also remain until you delete them. `macarchy setup status` lists recorded paths
even after teardown. Absent-only starters and externally connected personal
sources are kept; see [backup ownership](#existing-configuration-and-backups).

When setup created the canonical theme, teardown retires the active Macarchy
generation even after theme switches or undo. It restores the original wallpaper
and macOS appearance where Macarchy's values are still
present; appearance is compared with the active theme, not the setup-time theme.
Enabled macOS-look controls use their own recorded applied values.
User-changed values are kept and named in the report, as are missing original
wallpaper images and disconnected displays. A canonical theme that already existed
before setup remains external and is not retired.

A concurrent theme switch after teardown planning stops retirement with a retry
message. Run `macarchy setup teardown` again to validate the current theme and
finish any remaining restoration. Once retirement is recorded, recovery only
finishes that retirement and its cleanup: a fresh theme activation is a new
lifecycle, preserved and reported without restoring its native values.
Teardown does not reconnect absent default consumers when it is about to retire
its own canonical theme.

It does not cover clipboard history: if you enabled
clearing, run `macarchy clipboard disable` first. That removes the hourly
automatic-clear job, restores Maccy's two settings and keeps its history. It also
does not cover the idle screensaver: if you turned it on, run
`macarchy saver idle off` first. For
separately recorded legacy theme integrations,
also inspect `macarchy teardown --dry-run` before running `macarchy teardown`.
If teardown or restoration fails, keep the CLI and state, resolve its reported
blocker and finish recovery before uninstalling. After successful restoration,
remove the CLI separately if wanted:

```sh
HOMEBREW_NO_AUTOREMOVE=1 HOMEBREW_NO_INSTALL_CLEANUP=1 \
  brew uninstall --formula ramtinj95/tap/macarchy
```

Uninstalling does not purge your Macarchy state directory.


### Herdr desktop app

Herdr app 0.1.14 or newer is a separate opt-in consumer from terminal Herdr:

```toml
[presets]
herdr_app = true
```

Install `Herdr.app` in `/Applications` or `~/Applications` and open it once.
Review `macarchy environment plan` before applying: setup adopts only the
`theme` member in `~/.config/herdr-app/settings.json` and creates the watched
regular `themes/macarchy-current.json` palette. Keybindings, mods, fonts,
sizes, sessions and other settings remain user-owned. Disable the preset to
restore the original member; unowned existing palettes and owned-file drift
are refused, not overwritten.

`macarchy reconcile herdr-app` refreshes the palette from the active theme,
including older sealed generations; subsequent theme selections do this
automatically. Panels and terminal colors reload live, without app or core
restart. Layout-specific themes/colors and Herdr's theme-picker overrides
still take precedence over settings: use the standard Herdr layout without
such overrides to follow Macarchy. Macarchy never rewrites custom layouts.
The supported configuration home is `~/.config/herdr-app`.
