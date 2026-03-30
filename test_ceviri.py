import pandas as pd
from transformers import MarianMTModel, MarianTokenizer

# -----------------------------
# 1️⃣ Modeli yükle
# -----------------------------
model_name = "Helsinki-NLP/opus-mt-tc-big-tr-en"
tokenizer = MarianTokenizer.from_pretrained(model_name)
model = MarianMTModel.from_pretrained(model_name)

# -----------------------------
# 2️⃣ CSV'yi oku
# -----------------------------
df = pd.read_csv("/Users/yusufseyitoglu/Desktop/question_rows.csv")

# Çevirilecek kolonlar
columns_to_translate = ["text", "explanation"]

# Yeni kolonlar oluştur
df["text_en"] = ""
df["explanation_en"] = ""

# -----------------------------
# 3️⃣ Batch çeviri fonksiyonu
# -----------------------------
def translate_batch(text_list, batch_size=100):
    translated_texts = []
    for i in range(0, len(text_list), batch_size):
        batch = text_list[i:i+batch_size]
        translated = model.generate(**tokenizer(batch, return_tensors="pt", padding=True))
        for t in translated:
            translated_texts.append(tokenizer.decode(t, skip_special_tokens=True))
    return translated_texts

# -----------------------------
# 4️⃣ Her kolon için çeviri uygula
# -----------------------------
for col in columns_to_translate:
    print(f"Çevriliyor: {col}")
    df[f"{col}_en"] = translate_batch(df[col].astype(str).tolist(), batch_size=100)
    print(f"{col} tamamlandı.")

# -----------------------------
# 5️⃣ Yeni CSV olarak kaydet
# -----------------------------
df.to_csv("/Users/yusufseyitoglu/Desktop/question_rows_cevrilmis.csv", index=False)
print("Çeviri tamamlandı! 'question_rows_cevrilmis.csv' olarak kaydedildi.")