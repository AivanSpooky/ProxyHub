from __future__ import annotations

import json
import os
import threading
import tkinter as tk
from tkinter import messagebox
from urllib.parse import urlparse

import requests
from websocket import WebSocketApp

API_BASE = os.environ.get("PROXYHUB_API", "http://localhost:8000").rstrip("/")


def api_url(path: str) -> str:
    return f"{API_BASE}{path}"


def ws_url(user_id: int) -> str:
    parsed = urlparse(API_BASE)
    scheme = "wss" if parsed.scheme == "https" else "ws"
    netloc = parsed.netloc or "localhost:8000"
    return f"{scheme}://{netloc}/ws/connection-status/{user_id}"


class ProxyHubDesktop(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("ProxyHub client")
        self.geometry("520x420")
        self.status_var = tk.StringVar(value="Ожидание")
        self.details_var = tk.StringVar(value="")
        self.ws_app: WebSocketApp | None = None
        self._user_id: int | None = None

        frm = tk.Frame(self, padx=16, pady=16)
        frm.pack(fill=tk.BOTH, expand=True)
        tk.Label(frm, text="Вставьте ключ активации").pack(anchor="w")
        self.key_entry = tk.Entry(frm, width=56)
        self.key_entry.pack(fill=tk.X, pady=(4, 12))
        btns = tk.Frame(frm)
        btns.pack(fill=tk.X)
        tk.Button(btns, text="Подключиться", command=self.connect).pack(side=tk.LEFT)
        tk.Button(btns, text="Отключиться", command=self.disconnect).pack(side=tk.LEFT, padx=(8, 0))
        tk.Label(frm, text="Статус").pack(anchor="w", pady=(16, 0))
        tk.Label(frm, textvariable=self.status_var, fg="#2e7d32", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        tk.Label(frm, text="Параметры прокси / сообщения").pack(anchor="w", pady=(12, 0))
        tk.Message(frm, textvariable=self.details_var, anchor="nw", justify=tk.LEFT, width=480).pack(
            fill=tk.BOTH, expand=True
        )
        tk.Label(frm, text=f"API: {API_BASE}", fg="#666").pack(anchor="w", pady=(8, 0))

    def connect(self) -> None:
        key = self.key_entry.get().strip()
        if not key:
            messagebox.showwarning("Ключ", "Введите ключ активации")
            return
        self.status_var.set("Подключение…")
        self.details_var.set("")
        try:
            r = requests.post(api_url("/api/activate-key"), json={"activation_key": key}, timeout=30)
        except requests.RequestException as e:
            self.status_var.set("Ошибка сети")
            self.details_var.set(str(e))
            return

        if r.status_code != 200:
            try:
                detail = r.json().get("detail", r.text)
            except Exception:
                detail = r.text
            self.status_var.set("Нет свободных прокси" if r.status_code == 503 else "Ошибка")
            self.details_var.set(str(detail))
            return

        data = r.json()
        self._user_id = int(data["user_id"])
        self.details_var.set(f"{data['protocol']}://{data['host']}:{data['port']}")
        self.status_var.set("Подключено")
        self._start_ws(self._user_id)

    def _start_ws(self, user_id: int) -> None:
        self._stop_ws()

        def on_msg(_ws: WebSocketApp, msg: str) -> None:
            try:
                payload = json.loads(msg)
                st = payload.get("status", "")
                message = payload.get("message") or ""
                line = f"{st}: {message}".strip(": ")
                self.after(0, lambda s=st: self.status_var.set(s or self.status_var.get()))
                self.after(0, lambda: self._append(line))
            except json.JSONDecodeError:
                pass

        def run() -> None:
            self.ws_app = WebSocketApp(
                ws_url(user_id),
                on_message=on_msg,
                on_close=lambda *_: self.after(0, lambda: self.status_var.set("Отключено")),
            )
            self.ws_app.run_forever()

        threading.Thread(target=run, daemon=True).start()

    def _append(self, line: str) -> None:
        cur = self.details_var.get()
        self.details_var.set((cur + "\n" + line).strip())

    def _stop_ws(self) -> None:
        if self.ws_app:
            self.ws_app.close()
            self.ws_app = None

    def disconnect(self) -> None:
        self._stop_ws()
        self._user_id = None
        self.status_var.set("Отключено")


if __name__ == "__main__":
    ProxyHubDesktop().mainloop()
