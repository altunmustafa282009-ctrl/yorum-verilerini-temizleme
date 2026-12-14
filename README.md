# Yorum verilerini temizleme

Python ve Pandas ile yorumlardaki HTML etiketleri, gereksiz boşluklar ve eksik/geçersiz puanlar temizlenir.

Kurulum: `python -m pip install -r requirements.txt`

Önceki Selenium projesinin ürettiği `yorumlar.html` dosyasını bu klasöre koyun. `python veri_temizleme.py` komutu temiz_yorumlar.csv üretir. CSV girdisi de desteklenir (Yorum ve Puan sütunları).

Örnek test: `python veri_temizleme.py --ornek`. Örnek veriler sentetiktir, gerçek müşteri yorumları değildir.
