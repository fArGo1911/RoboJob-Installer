"""Check one plugin file on this PC, the way RoboJob would, without switching anything on:

    python devtools/plugin_check.py path/to/plugin.py [--query WORDS] [--location PLACE] [--country GB] [--days N] [--max-items N]

It prints the listing (read from the file, never run), then runs the plugin once in its own process (jf/plugins.run), then the hosts the plugin
reached, then the check of each advert against the connector standard (jf/plugins.check_items), then the full-text check of the five-advert test
(jf/generic_actor.judge). Uses the installed RoboJob plugin runner and validator.

There is no switch-on and no profile: no setting is read or written, no profile folder is used, and nothing is saved. The plugin itself may use the
network (that is its job), so run only a plugin you trust. Exit code 0: the file is usable, the run finished and every advert was accepted (at least one).
Exit code 1: anything else, with the plain reason printed. The full-text line is advice and does not change the exit code."""
import argparse
import os
import sys
import tempfile
from pathlib import Path

DEFAULT_APP = Path(__file__).resolve().parent.parent


def say(text=""):
    print(text, flush=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="List, run and check one trusted RoboJob plugin file. Nothing is switched on.")
    ap.add_argument("plugin", help="the plugin file (one .py file)")
    ap.add_argument("--app", type=Path, default=DEFAULT_APP, help="RoboJob program folder containing jf and its launcher")
    ap.add_argument("--query", default="example")
    ap.add_argument("--location", default="Exampleton")
    ap.add_argument("--country", default="GB")
    ap.add_argument("--days", type=int, default=7, help="posted within this many days")
    ap.add_argument("--max-items", type=int, default=5)
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")

    app = args.app.resolve()
    if not ((app / "jf").is_dir() or (app / "native-release.json").is_file()):
        ap.error("choose the installed RoboJob program folder (--app)")
    sys.path.insert(0, str(app))
    with tempfile.TemporaryDirectory(prefix="robojob-plugin-check-") as profile:
        previous = os.environ.get("JOBFINDER_PROFILE")
        os.environ["JOBFINDER_PROFILE"] = profile
        try:
            return check(args)
        finally:
            if previous is None:
                os.environ.pop("JOBFINDER_PROFILE", None)
            else:
                os.environ["JOBFINDER_PROFILE"] = previous


def check(args):
    from jf import generic_actor, plugins

    # Absolute, because the plugin's process starts in an empty working folder.
    path = str(Path(args.plugin).resolve())
    entry = plugins.describe(path)
    say(f"Plugin file: {path}")
    say("Listing (read from the file, not run)")
    say(f"  name: {entry['name'] or '-'}")
    say(f"  markets: {', '.join(entry['markets']) or '-'}")
    say(f"  usable: {'yes' if entry['usable'] else 'no'}")
    say(f"  sha256: {entry['sha256'] or '-'}")
    if not entry["usable"]:
        say(f"  why not: {entry['why']}")
        say("RESULT: not run")
        return 1

    search = {"query": args.query, "location": args.location, "country": args.country,
              "posted_within_days": args.days, "max_items": args.max_items}
    r = plugins.run(path, search)
    say("Run (its own process, only the five search values)")
    say(f"  outcome: {r['state']}")
    say(f"  text: {r['text']}")
    say(f"  hosts reached: {', '.join(r['hosts']) or 'none'}  (a log, not a block)")
    if r["cut"]:
        say(f"  cut: {r['cut']['returned']} returned, {r['cut']['kept']} kept")
    if r["state"] != "ran":
        say("RESULT: the run did not finish")
        return 1

    checked = plugins.check_items(r["items"], entry["name"])
    say("Check (the connector standard's required fields)")
    say(f"  accepted: {len(checked['adverts'])}")
    say(f"  refused: {checked['refused']}")
    for why, n in sorted(checked["reasons"].items()):
        say(f"    {why}: {n}")
    verdict = generic_actor.judge({}, r["items"])
    say("Full text (the five-advert test; advice only)")
    say(f"  {'ok' if verdict['ok'] else 'problems'}: " + (", ".join(
        p["kind"] + (f" {p['count']} of {p['of']}" if "count" in p and "of" in p else "") for p in verdict["problems"]) or "none"))

    good = bool(checked["adverts"]) and not checked["refused"]
    say("RESULT: ok" if good else "RESULT: not all adverts were accepted")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
