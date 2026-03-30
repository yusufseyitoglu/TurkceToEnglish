# TurkceToEnglish

Kucuk bir Python scripti ile CSV dosyasindaki Turkce metinleri Ingilizceye cevirir.

## Ne yapiyor?
- `text` ve `explanation` kolonlarini cevirir.
- Hugging Face `Helsinki-NLP/opus-mt-tc-big-tr-en` modelini kullanir.
- Sonucu yeni bir CSV olarak kaydeder.

## Kurulum
```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas transformers torch sentencepiece
```

## Kullanim
`test_ceviri.py` dosyasindaki giris/cikis CSV yollarini kendi bilgisayarina gore guncelle:

- Giris: `question_rows.csv`
- Cikis: `question_rows_cevrilmis.csv`

Calistirmak icin:
```bash
python test_ceviri.py
```

## Not
Bu proje API key gerektirmez. Model yerelde yuklenip calisir.
