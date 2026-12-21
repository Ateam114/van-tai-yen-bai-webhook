import json, os, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "5000"))
FB_VERIFY_TOKEN = os.environ.get("FB_VERIFY_TOKEN", "vantaiyenbai_verify_2026")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "9086578017:AAHNrnCGEMH8EnJBpeFBl4UOIW7n-0G6R7k")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "@vantaiyenbai")

def send_telegram_message(text: str) -> None:
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = urllib.parse.urlencode({"chat_id": TELEGRAM_CHAT_ID, "text": text}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, method="POST")
    with urllib.request.urlopen(req, timeout=10) as resp:
        resp.read()

class WebhookHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/privacy":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            html = "<!doctype html><html><head><meta charset=\"utf-8\"><title>Privacy Policy - Dich Vu Van Tai TP Yen Bai (0836409288)</title></head><body><h1>Privacy Policy</h1><p>Dich Vu Van Tai TP Yen Bai (0836409288) only processes Facebook Page messages and comments to assist customers. We do not sell or share personal data with third parties. Contact: 0836409288.</p></body></html>"
            self.wfile.write(html.encode("utf-8"))
            return
        if parsed.path != "/webhook":
            self.send_response(404); self.end_headers(); return
        params = urllib.parse.parse_qs(parsed.query)
        if params.get("hub.mode", [""])[0] == "subscribe" and params.get("hub.verify_token", [""])[0] == FB_VERIFY_TOKEN:
            self.send_response(200); self.end_headers()
            self.wfile.write(params.get("hub.challenge", [""])[0].encode("utf-8"))
        else:
            self.send_response(403); self.end_headers()

    def do_POST(self) -> None:
        if urllib.parse.urlparse(self.path).path != "/webhook":
            self.send_response(404); self.end_headers(); return
        length = int(self.headers.get("Content-Length", "0"))
        data = json.loads(self.rfile.read(length).decode("utf-8"))
        if data.get("object") == "page":
            for entry in data.get("entry", []):
                for event in entry.get("messaging", []):
                    msg = event.get("message")
                    if not msg or msg.get("is_echo"):
                        continue
                    sender_id = event.get("sender", {}).get("id", "unknown")
                    text = msg.get("text", "[Tin nhan dinh kem]")
                    send_telegram_message(f"📩 TIN NHAN MOI TU FACEBOOK PAGE\n👤 Khach (ID): {sender_id}\n💬 Noi dung: {text}")
                for change in entry.get("changes", []):
                    if change.get("field") == "feed":
                        val = change.get("value", {})
                        if val.get("item") == "comment" and val.get("verb") == "add":
                            sender_name = (val.get("from") or {}).get("name") or val.get("sender_name") or "unknown"
                            msg_text = val.get("message") or "[Bình luận đính kèm]"
                            send_telegram_message(f"💬 BÌNH LUẬN MỚI TRÊN FACEBOOK PAGE\n👤 Người bình luận: {sender_name}\n📝 Nội dung: {msg_text}")
        self.send_response(200); self.end_headers(); self.wfile.write(b"EVENT_RECEIVED")

if __name__ == "__main__":
    HTTPServer(("0.0.0.0", PORT), WebhookHandler).serve_forever()
