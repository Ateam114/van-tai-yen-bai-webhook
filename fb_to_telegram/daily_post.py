import datetime, os, urllib.parse, urllib.request

PAGE_ID = os.environ.get("FB_PAGE_ID", "1474355309098427")
ACCESS_TOKEN = os.environ["FB_PAGE_TOKEN"]

POSTS = [
    "🚚 DỊCH VỤ VẬN TẢI TP YÊN BÁI – NHẬN CHỞ HÀNG & CHUYỂN NHÀ TRỌN GÓI 🚚\n\n✅ Nội thành TP Yên Bái ↔ các huyện\n✅ Tuyến Yên Bái ↔ Hà Nội, Bắc Ninh và các tỉnh lân cận\n✅ Bốc xếp cẩn thận, đúng giờ, báo giá minh bạch\n\n📞 Hotline / Zalo: 0836.409.288",
    "📦 CẦN GỬI HÀNG HAY CHUYỂN TRỌ TẠI TP YÊN BÁI? GỌI LÀ CÓ XE NGAY!\n\n🔹 Xe tải đa tải trọng, sạch sẽ, chằng buộc chắc chắn\n🔹 Hỗ trợ bốc xếp tận nơi, không phát sinh chi phí\n\n📞 Liên hệ báo giá nhanh: 0836.409.288 (Zalo/Call)",
    "🏠 CHUYỂN NHÀ – CHUYỂN VĂN PHÒNG TRỌN GÓI TẠI YÊN BÁI\n\n✔️ Nhanh gọn – An toàn – Đúng hẹn\n✔️ Giá cả hợp lý, phục vụ 24/7 kể cả cuối tuần\n\n📞 Gọi ngay: 0836.409.288 để được tư vấn miễn phí!",
]

def publish_post(message: str) -> str:
    url = f"https://graph.facebook.com/v21.0/{PAGE_ID}/feed"
    payload = urllib.parse.urlencode({"message": message, "access_token": ACCESS_TOKEN}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")

if __name__ == "__main__":
    day_idx = datetime.datetime.utcnow().timetuple().tm_yday % len(POSTS)
    print("DAILY_POST_OK:", publish_post(POSTS[day_idx]))
