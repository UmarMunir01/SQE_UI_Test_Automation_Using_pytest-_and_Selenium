"""Reusable browser and local-server fixtures for Selenium tests."""

import os
import shutil
import threading
from pathlib import Path

import pytest
from werkzeug.serving import make_server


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
    """Start one Brave, Chrome, or Edge session for the UI test run."""
    from selenium import webdriver

    browser_name = os.getenv("SELENIUM_BROWSER", "brave").strip().lower()
    headless = os.getenv("SELENIUM_HEADLESS", "false").strip().lower() in {
        "1", "true", "yes", "on"
    }
    if browser_name == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--no-first-run")
        options.set_capability("unhandledPromptBehavior", "accept")
        driver = webdriver.Edge(options=options)
    elif browser_name in {"brave", "chrome"}:
        options = webdriver.ChromeOptions()
        if browser_name == "brave":
            configured_path = os.getenv("BRAVE_BINARY")
            candidates = [configured_path] if configured_path else []
            for env_name in ("LOCALAPPDATA", "PROGRAMFILES", "PROGRAMFILES(X86)"):
                install_root = os.getenv(env_name)
                if install_root:
                    candidates.append(
                        str(Path(install_root) / "BraveSoftware" / "Brave-Browser" / "Application" / "brave.exe")
                    )
            brave_binary = next(
                (path for path in candidates if path and Path(path).is_file()),
                shutil.which("brave-browser") or shutil.which("brave"),
            )
            if not brave_binary:
                pytest.fail(
                    "Brave was not found. Set BRAVE_BINARY to brave.exe or install Brave."
                )
            options.binary_location = brave_binary
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--disable-extensions")
        options.add_argument("--no-first-run")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.set_capability("unhandledPromptBehavior", "accept")
        driver = webdriver.Chrome(options=options)
    else:
        pytest.fail("SELENIUM_BROWSER must be 'brave', 'chrome', or 'edge'.")

    driver.implicitly_wait(0)
    driver.set_window_size(1440, 1000)
    yield driver
    driver.quit()


@pytest.fixture
def browser(browser_session):
    """Reuse the visible browser while clearing state between UI tests."""
    browser_session.delete_all_cookies()
    browser_session.get("about:blank")
    return browser_session
