import json
from deep_translator import GoogleTranslator

# Load file HSK2 có sẵn
with open("hsk2_full.json", "r", encoding="utf-8") as f:
    data = json.load(f)

translator = GoogleTranslator(source="en", target="vi")

for item in data:
    try:
        item["vietnamese"] = translator.translate(item["vietnamese"])
    except Exception as e:
        print("Lỗi dịch:", e, "-> giữ nguyên:", item["vietnamese"])

# Xuất ra file mới
with open("hsk2_full_vi.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("Đã tạo file hsk2_full_vi.json")
