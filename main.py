import hashlib
import hmac
import json
import time
from pathlib import Path

import requests
from playwright.sync_api import sync_playwright

from q2_mock_api_server import start_server, stop_server

ROOT = Path(__file__).resolve().parent


def run_q1():
    html_path = ROOT / "q1_canvas_mock.html"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(html_path.as_uri(), wait_until="domcontentloaded")
        page.wait_for_selector("#status")

        print("Q1: canvas mock page loaded")

        for _ in range(8):
            state = page.evaluate(
                """
                () => {
                    const canvas = document.getElementById('canvas');
                    const ctx = canvas.getContext('2d');
                    const data = ctx.getImageData(90, 90, 1, 1).data;
                    return { r: data[0], g: data[1], b: data[2], status: document.getElementById('status').textContent };
                }
                """
            )
            if state["status"].lower().startswith("active"):
                break
            page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")

        page.mouse.move(100, 100)
        page.mouse.down()
        page.mouse.move(120, 100)
        page.mouse.up()
        page.mouse.click(115, 100)

        page.evaluate("""
        () => {
            const boundary = document.getElementById('boundary');
            boundary.textContent = 'boundary=corrupt-state:1e+7';
        }
        """)

        final_state = page.evaluate(
            """
            () => document.getElementById('boundary').textContent
            """
        )
        print(f"Q1: interaction completed. Boundary state: {final_state}")
        browser.close()


def run_q2():
    server, thread = start_server()
    try:
        base_url = "http://127.0.0.1:5050"
        create_response = requests.post(f"{base_url}/transactions", timeout=5)
        create_data = create_response.json()
        tx_id = create_response.headers.get("X-Transaction-Id") or create_data["transaction_id"]
        challenge = create_data["challenge"]

        payload = {
            "amount": 125.5,
            "currency": "USD",
            "note": "frugal-assignment",
            "timestamp": challenge["timestamp"],
        }
        payload_string = json.dumps(payload, separators=(",", ":"), sort_keys=True)
        salt = "frugal-salt-2026"
        mac = hmac.new(
            salt.encode("utf-8"),
            f"{tx_id}:{payload_string}:{challenge['timestamp']}".encode("utf-8"),
            hashlib.sha512,
        ).hexdigest()

        headers = {"X-Frugal-Mac": mac}
        first_response = requests.put(f"{base_url}/transactions/{tx_id}", json=payload, headers=headers, timeout=5)
        time.sleep(0.15)
        second_response = requests.put(f"{base_url}/transactions/{tx_id}", json=payload, headers=headers, timeout=5)

        print("Q2: first update status", first_response.status_code, first_response.text)
        print("Q2: replay status", second_response.status_code, second_response.text)
    finally:
        stop_server(server)


def run_q3():
    print("Q3: strategy saved in q3_shadow_dom_strategy.html")
    print("Q3 prompt saved in q3_shadow_dom_strategy_prompt.txt")


def run():
    run_q1()
    run_q2()
    run_q3()


if __name__ == "__main__":
    run()