"""Reusable browser and local-server fixtures for Selenium UI tests."""

import os
import shutil
import threading
from pathlib import Path

import pytest
from werkzeug.serving import make_server


def _find_binary(candidates, which_names):
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return str(Path(candidate))
    for name in which_names:
        found = shutil.which(name)
        if found:
            return found
    return None


def _find_chrome_binary():
    configured = os.getenv("CHROME_BINARY")
    roots = [
        os.getenv("PROGRAMFILES"),
        os.getenv("PROGRAMFILES(X86)"),
        os.getenv("LOCALAPPDATA"),
    ]
    candidates = [configured] + [
        str(Path(root) / "Google" / "Chrome" / "Application" / "chrome.exe")
        for root in roots
        if root
    ] + [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    return _find_binary(candidates, ("google-chrome", "google-chrome-stable", "chromium", "chrome"))


def _find_brave_binary():
    configured = os.getenv("BRAVE_BINARY")
    roots = [
        os.getenv("LOCALAPPDATA"),
        os.getenv("PROGRAMFILES"),
        os.getenv("PROGRAMFILES(X86)"),
    ]
    candidates = [configured] + [
        str(Path(root) / "BraveSoftware" / "Brave-Browser" / "Application" / "brave.exe")
        for root in roots
        if root
    ] + [
        "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    ]
    return _find_binary(candidates, ("brave-browser", "brave"))


def _find_edge_binary():
    configured = os.getenv("EDGE_BINARY")
    roots = [
        os.getenv("PROGRAMFILES"),
        os.getenv("PROGRAMFILES(X86)"),
        os.getenv("LOCALAPPDATA"),
    ]
    candidates = [configured] + [
        str(Path(root) / "Microsoft" / "Edge" / "Application" / "msedge.exe")
        for root in roots
        if root
    ] + [
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    return _find_binary(candidates, ("microsoft-edge", "msedge"))


def _resolve_browser_name():
    requested = os.getenv("SELENIUM_BROWSER", "auto").strip().lower()
    if requested and requested != "auto":
        return requested
    if _find_chrome_binary():
        return "chrome"
    if _find_brave_binary():
        return "brave"
    if _find_edge_binary():
        return "edge"
    if shutil.which("firefox"):
        return "firefox"
    return "chrome"


@pytest.fixture
def live_server(app):
    """Serve the isolated test app on an ephemeral local port."""
    server = make_server("127.0.0.1", 0, app, threaded=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    thread.join(timeout=5)
    server.server_close()


@pytest.fixture(scope="session")
def browser_session():
    """Start one WebDriver session for the UI test run with auto-detection."""
    from selenium import webdriver

    browser_name = _resolve_browser_name()
    headless = os.getenv("SELENIUM_HEADLESS", "false").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }

    if browser_name == "edge":
        options = webdriver.EdgeOptions()
        configured_edge = os.getenv("EDGE_BINARY")
        if configured_edge:
            options.binary_location = configured_edge
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--no-first-run")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.set_capability("unhandledPromptBehavior", "accept")
        driver = webdriver.Edge(options=options)
    elif browser_name in {"brave", "chrome"}:
        options = webdriver.ChromeOptions()
        if browser_name == "brave":
            brave_binary = _find_brave_binary()
            if not brave_binary:
                pytest.fail(
                    "Brave was not found. Set BRAVE_BINARY to brave.exe or install Brave."
                )
            options.binary_location = brave_binary
        else:
            configured_chrome = os.getenv("CHROME_BINARY")
            if configured_chrome:
                options.binary_location = configured_chrome
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1000")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--no-first-run")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.set_capability("unhandledPromptBehavior", "accept")
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        options.add_argument("--width=1440")
        options.add_argument("--height=1000")
        options.set_capability("unhandledPromptBehavior", "accept")
        driver = webdriver.Firefox(options=options)
    else:
        pytest.fail(
            "SELENIUM_BROWSER must be 'auto', 'chrome', 'brave', 'edge', or 'firefox'."
        )

    driver.implicitly_wait(0)
    driver.set_window_size(1440, 1000)
    yield driver
    driver.quit()


@pytest.fixture
def browser(browser_session):
    """Reuse the browser session while isolating cookies and navigation state."""
    browser_session.delete_all_cookies()
    browser_session.get("about:blank")
    return browser_session
