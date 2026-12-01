"""Closed, guest-only managed-focus lifecycle journey; no package installs or TCC changes."""
import base64
import json
from pathlib import PurePosixPath
import shlex

import verify_common as v

LABEL = "io.github.ramtinj95.macarchy.focus-ring"
PLIST = "/Users/omarchy/Library/LaunchAgents/" + LABEL + ".plist"
DISABLED = ("desktop", "top_bar", "terminal", "shell", "prompt", "history", "editor")
PERSIST_SECONDS = 305
MISSING_DEFAULTS = {name: "failed" for name in (
    "atuin", "bat", "btop", "eza", "neovim", "sketchybar", "starship", "wallpaper", "yazi")}
MISSING_DEFAULTS["kitty"] = "drifted"
q = shlex.quote


def profile(provider, width=5):
    if provider not in ("lean", "disabled"):
        raise ValueError("This journey does not install or adopt Borders.")
    if not isinstance(width, (int, float)) or isinstance(width, bool) or not 1 <= width <= 5:
        raise ValueError("Focus width must be between 1 and 5 points.")
    return v.profile_toml([("focus_ring", provider)] + [(name, "disabled") for name in DISABLED]).replace(
        '[focus_ring]\nprovider = "' + provider + '"',
        '[focus_ring]\nprovider = "' + provider + '"\nwidth = ' + str(width))


def assess_runtime(before, after, *, changed_theme=False):
    """PID/start/palette proof, not a heartbeat or hung-runloop qualification."""
    failures = []
    if any(before.get(key) != after.get(key) for key in ("pid", "started", "executablePath")):
        failures.append("the helper restarted or changed executable")
    if changed_theme:
        if before.get("generationID") == after.get("generationID"):
            failures.append("canonical theme generation did not change")
        if (before.get("accent"), after.get("accent")) != ("#cba6f7", "#7aa2f7"):
            failures.append("the helper did not acknowledge the expected canonical accents")
    return failures


def assess_width(before, after, expected):
    failures = assess_runtime(before, after)
    if any(before.get(key) != after.get(key) for key in ("generationID", "accent")):
        failures.append("width apply changed the canonical theme")
    if before.get("width") != 5 or after.get("width") != expected:
        failures.append("the helper did not acknowledge the configured visible width")
    return failures


def assess_idle(before, after, record_before, record_after, stat_before, stat_after):
    elapsed = after["sampled"] - before["sampled"]
    if any(before[key] != after[key] for key in ("pid", "start")) or elapsed <= 300:
        raise ValueError("no same-process observation beyond 300 seconds")
    if record_before != record_after or stat_before != stat_after:
        raise ValueError("idle runtime file was rewritten")
    delta = {key: after[key] - before[key] for key in ("logical_writes", "disk_bytes_written")}
    if any(delta.values()):
        raise ValueError("idle helper wrote to the filesystem: " + str(delta))
    return {"seconds": elapsed, **delta, "logical_write_bytes_per_second": 0,
            "runtime_file_replacements": 0, "hung_runloop_detection": False}


def assess_stopped(result):
    return (
        result.get("outcome") == "drifted" and result.get("transaction_status") == "clear"
        and result.get("providers", {}).get("focus_ring") == "lean"
        and any(row.get("adapter_id") == "lean-focus-ring" and row.get("status") == "failed"
                and "the owned lean service is stopped" in row.get("message", "")
                for row in result.get("theme", []))
        and any(row.get("id") == "lean_focus_service" and row.get("status") == "install_required"
                for row in result.get("entries", []))
    )


def assess_restarted(result, before, after):
    rows = result.get("reconciliation", [])
    lean_rows = [row for row in rows if row.get("adapter_id") == "lean-focus-ring"]
    return (
        result.get("outcome") == "success" and len(rows) == 2 and len(lean_rows) == 1
        and {row.get("adapter_id"): row.get("status") for row in rows}
        == {"lean-focus-ring": "applied", "macos-appearance": "applied"}
        and lean_rows[0].get("message", "").startswith("Started stopped owned lean service. ")
        and (before["pid"], before["started"]) != (after["pid"], after["started"])
        and all(before[key] == after[key] for key in ("generationID", "accent", "executablePath"))
    )


def failure_cleanup(cli, absent, report, flags):
    try:
        result = cli("failure-teardown", "environment", "teardown", *flags, expected=(0, 1))
        if not assess_restoration(result) and not (
            result.get("outcome") in ("absent", "restored")
            and result.get("transaction_status") == "clear"
        ):
            raise ValueError("failure teardown did not establish a cleared environment")
    except Exception as error:
        report.setdefault("cleanup_errors", []).append(str(error))
    finally:
        try:
            absent("failure-service-absent")
        except Exception as error:
            report.setdefault("cleanup_errors", []).append(str(error))


def assess_restoration(result):
    """Accept only the pre-existing missing-default-consumer failure, not any exit 1."""
    expected = dict(MISSING_DEFAULTS, **{"lean-focus-ring": "applied", "macos-appearance": "applied"})
    rows = result.get("theme", [])
    actual = {row.get("adapter_id"): row.get("status") for row in rows}
    message = "Required theme reconciliation of the default consumer set failed; run 'macarchy reconcile'."
    return (
        result.get("outcome") == "blocked" and result.get("mutated") is True
        and result.get("transaction_status") == "clear"
        and result.get("message", "").endswith(message)
        and len(rows) == len(expected) and actual == expected
        and all(row.get("requirement") == "required" for row in rows)
        and next((row.get("message") for row in rows if row.get("adapter_id") == "lean-focus-ring"), "")
        == "Stopped and unregistered owned lean; no Borders state was adopted or changed."
    )


def run_journey(client, record, evidence, report, upgrade=None):
    report["not_covered"] = [
        "Homebrew-installed Macarchy or release archive",
        "guided setup or providers other than the isolated lean-only profile",
        "theme set --dry-run, native pixels or consumers other than lean acknowledgement",
        "keybindings, GUI menus, viewers, popups and native permission prompts",
        "network, browser and paths outside the declared mutation scope",
        "physical hardware",
    ]
    source = record["guest"]["source"]
    binary = record["guest"]["binary"]
    if upgrade is not None:
        binary = "/opt/homebrew/bin/macarchy"
        report["not_covered"][0] = "Actual Homebrew installation, receipts and upgrade/cleanup commands"
    helper = str(PurePosixPath(binary).parent / "macarchy-focus-ring")
    scratch = source + "/" + evidence.name
    root = scratch + "/state"
    path = scratch + "/profile.toml"
    flags = ["--state-root", root, "--json"]
    section = report["lean"] = {"known_limits": [
        "Retina/multiple displays", "ordinary Spaces", "broad real apps", "long-running stability",
        "native managed Borders handoff (covered by injected ownership/recovery tests)",
        "release archive/install provenance",
        "full teardown convergence: absent default consumers fail after owned lean removal",
    ], "mutation_scope": {"state": root, "profile": path, "launch_agent": PLIST,
                           "native_appearance": "guest-only canonical theme preference"}}
    sh = v.runner(client, evidence, report)

    def cli(name, *arguments, expected=0):
        command = v.step_command(binary, list(arguments))
        codes = expected if isinstance(expected, tuple) else (expected,)
        if expected:
            command = "/bin/zsh -c " + q(
                command + "; rc=$?; " + " || ".join("test $rc -eq " + str(code) for code in codes))
        raw = sh(name, command, timeout=60)
        value = json.loads(raw)
        if not expected and v.blockers(value):
            raise v.Failed(name + " reported blocked/adoption state; no auto-approval")
        return value

    def write_profile(provider, first=False, width=5):
        encoded = base64.b64encode(profile(provider, width).encode()).decode()
        sh("profile-" + provider,
           ("set -C; " if first else "") + "printf %s " + q(encoded)
           + " | /usr/bin/base64 -D > " + q(path))

    def runtime(name):
        return json.loads(sh(name, "/bin/cat " + q(root + "/environment/lean-focus-runtime.json")))

    def doctor(name, expected=0):
        result = cli(name, "environment", "doctor", "--profile", path, *flags, expected=expected)
        if not expected:
            if result.get("providers", {}).get("focus_ring") != "lean" \
                    or result.get("outcome") != "converged":
                raise v.Failed(name + " did not report the selected lean provider converged")
        elif not assess_stopped(result):
            raise v.Failed(name + " did not expose the stopped service")
        return result

    def absent(name):
        sh(name, "test ! -e " + q(PLIST) + " && test ! -L " + q(PLIST)
           + " && { /usr/bin/pgrep -u $(id -u) -x 'macarchy-focus.*'; rc=$?; test $rc -eq 1; }"
           + " && { /bin/launchctl print gui/$(id -u)/" + q(LABEL)
           + "; rc=$?; test $rc -eq 113; }"
           + " && " + " && ".join(
               "test ! -e " + q(root + "/environment/" + item)
               + " && test ! -L " + q(root + "/environment/" + item)
               for item in ("ownership.json", "transaction.json", "lean-focus-runtime.json")))

    def restored(name, *arguments):
        result = cli(name, *arguments, expected=1)
        if not assess_restoration(result):
            raise v.Failed(name + " did not show exact owned lean removal/default-consumer limitation")
        section[name] = {"owned_lean": "removed", "overall_outcome": "blocked",
                         "missing_default_consumers": MISSING_DEFAULTS}
        absent(name + "-service-absent")

    # Native session and ownership prerequisites precede every product mutation.
    v.require_console_user(client, evidence, report)
    sh("scratch-absent", v.absent(scratch), blocked=True)
    sh("lean-plist-absent", v.absent(PLIST), blocked=True)
    sh("no-incumbents",
       "/usr/bin/pgrep -u $(id -u) -x 'borders|macarchy-focus.*'; rc=$?; test $rc -eq 1",
       blocked=True)
    for label in ("homebrew.mxcl.borders", "sh.brew.borders", LABEL):
        plist = "/Users/omarchy/Library/LaunchAgents/" + label + ".plist"
        sh("registration-absent-" + label,
           "test ! -e " + q(plist) + " && test ! -L " + q(plist)
           + " && { /bin/launchctl print gui/$(id -u)/" + q(label)
           + "; rc=$?; test $rc -eq 113; }", blocked=True)
    if upgrade is None:
        sh("helper-build", "cd " + q(source) + " && env " + v.DEVELOPER_DIR
           + " swift build --product macarchy-focus-ring", timeout=180)
    else:
        section["known_limits"].remove("release archive/install provenance")
    section["helper_sha256"] = sh("helper-sha256", "shasum -a 256 " + q(helper)).split()[0]
    sh("scratch-create", "umask 077; mkdir " + q(scratch))
    meter = scratch + "/lean-io"
    sh("io-meter-build", "env " + v.DEVELOPER_DIR + " /usr/bin/clang -Wall -Wextra -Werror "
       + q(source + "/Scripts/vm/lean-io.c") + " -o " + q(meter), timeout=30)
    write_profile("lean", first=True)
    may_own_service = False
    try:
        section["plan"] = cli("setup-plan", "setup", "plan", "--profile", path, *flags)
        may_own_service = True  # Apply can fail after registering; always use product teardown.
        section["apply"] = cli("setup-apply", "setup", "apply", "--profile", path, *flags)
        doctor("initial-doctor")
        # Set a known first theme through the real CLI; no synthetic runtime/palette files.
        cli("theme-catppuccin", "theme", "set", "catppuccin-mocha", *flags)
        doctor("catppuccin-doctor")
        before = runtime("before-theme")
        cli("theme-tokyo", "theme", "set", "tokyo-night", *flags)
        doctor("tokyo-doctor")
        changed = runtime("after-theme")
        section["theme_failures"] = assess_runtime(before, changed, changed_theme=True)
        if section["theme_failures"]:
            raise v.Failed("; ".join(section["theme_failures"]))

        # Profile intent alone must drift, then environment apply must publish
        # width through its generation pointer without restarting the helper.
        write_profile("lean", width=2.5)
        drifted = cli("width-unapplied-doctor", "environment", "doctor", "--profile", path,
                      *flags, expected=1)
        if drifted.get("generation", {}).get("status") != "drifted":
            raise v.Failed("unapplied width edit did not report environment generation drift")
        unchanged = runtime("width-before-apply")
        if unchanged != changed:
            raise v.Failed("editing the profile changed the running helper before apply")
        section["width_apply"] = cli("width-apply", "environment", "apply", "--profile", path, *flags)
        doctor("width-applied-doctor")
        resized = runtime("width-after-apply")
        section["width_failures"] = assess_width(changed, resized, 2.5)
        if section["width_failures"]:
            raise v.Failed("; ".join(section["width_failures"]))
        section["visible_width"] = {"before": changed["width"], "after": resized["width"],
                                    "same_process": True, "pixels": "not measured"}
        changed = resized

        if upgrade is not None:
            upgrade(sh, cli, runtime, root)
            doctor("package-upgraded-doctor")
            changed = runtime("package-upgraded-runtime")

        # SIGTERM is handled normally, not a crash: KeepAlive must leave it stopped.
        sh("terminate-owned-job", "/bin/launchctl kill SIGTERM gui/$(id -u)/" + q(LABEL))
        sh("settle-owned-stop", "/bin/sleep 1")
        doctor("terminated-doctor", expected=1)
        section["stopped_reconcile"] = cli("repair-reconcile", "reconcile", "lean-focus-ring", *flags)
        doctor("reconciled-doctor")
        restarted = runtime("after-reconcile")
        if not assess_restarted(section["stopped_reconcile"], changed, restarted):
            raise v.Failed("reconcile did not report and acknowledge restarting the stopped owned job")

        # A deliberate stopped-owned-job fault, not a fabricated status receipt.
        sh("stop-owned-job", "/bin/launchctl bootout gui/$(id -u)/" + q(LABEL))
        doctor("stopped-doctor", expected=1)
        cli("repair-apply", "environment", "apply", "--profile", path, *flags)
        doctor("repaired-doctor")
        repaired = runtime("before-duration")
        pid = str(int(repaired["pid"]))
        io_before = json.loads(sh("io-before", q(meter) + " " + pid))
        stat_command = "/usr/bin/stat -f '%i:%m:%c:%z' " + q(root + "/environment/lean-focus-runtime.json")
        stat_before = sh("runtime-stat-before", stat_command)
        sh("beyond-preview-duration", "/bin/sleep " + str(PERSIST_SECONDS),
           timeout=PERSIST_SECONDS + 10)
        io_after = json.loads(sh("io-after", q(meter) + " " + pid))
        stat_after = sh("runtime-stat-after", stat_command)
        doctor("persistent-doctor")
        persisted = runtime("after-duration")
        section["duration_failures"] = assess_runtime(repaired, persisted)
        if section["duration_failures"]:
            raise v.Failed("; ".join(section["duration_failures"]))
        section["idle_io"] = assess_idle(
            io_before, io_after, repaired, persisted, stat_before, stat_after)
        section["runtime"] = {"before_theme": before, "after_theme": changed,
                              "before_duration": repaired, "after_duration": persisted}
        write_profile("disabled")
        restored("disable", "environment", "apply", "--profile", path, *flags)
        write_profile("lean")
        cli("re-enable", "environment", "apply", "--profile", path, *flags)
        doctor("re-enabled-doctor")
        restored("teardown", "environment", "teardown", *flags)
        may_own_service = False
        section["result"] = "passed"
        return "passed"
    finally:
        if may_own_service:
            failure_cleanup(cli, absent, report, flags)
