"""Runs tests/selftest.html against index.html in headless Chrome."""
import html, os, pathlib, re, shutil, subprocess, sys, tempfile

root = pathlib.Path(__file__).resolve().parent.parent
chrome = os.environ.get("CHROME") or next(filter(None, map(shutil.which, ["google-chrome", "chromium", "chrome"])), None)
if not chrome:
    sys.exit("Chrome not found. Set CHROME to its path.")
page = (root / "index.html").read_text(encoding="utf-8")
script = (root / "tests" / "selftest.html").read_text(encoding="utf-8")
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    target = pathlib.Path(tmp) / "test.html"
    target.write_text(page.replace("</body></html>", "") + script + "</body></html>", encoding="utf-8")
    log = pathlib.Path(tmp) / "dom.html"
    with open(log, "wb") as out:
        done = subprocess.run(
            [chrome, "--headless", "--disable-gpu", "--no-sandbox", "--no-first-run", "--window-size=1366,800",
             f"--user-data-dir={tmp}/profile", "--virtual-time-budget=10000", "--dump-dom", target.as_uri()],
            stdout=out, stderr=subprocess.PIPE, timeout=120)
    dom = log.read_text(encoding="utf-8", errors="replace")
found = re.search(r'<html[^>]*data-test="([^"]*)"', dom)
if not found:
    sys.exit("The self-test did not finish, so the page script probably failed to load.")
results = html.unescape(found.group(1)).split(" | ")
print("\n".join(results))
sys.exit(0 if all(r.startswith("PASS") for r in results) else 1)
