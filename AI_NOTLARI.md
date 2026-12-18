# AI Kullanım Notları

Kullanılan araç: GitHub Copilot (Agent modu)

## Prompt 1: Plan, şema ve temel API

- **Tarih:** 14.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** Proje dosyalarını, SQLite şemasını ve temel endpoint'leri oluşturmak.
- **Prompt (tam metin):**

Python 3.11 ve Flask ile bir REST API geliştiriyorum (ders ödevi). Kaynak: futbolcu. Şu dosyaları oluştur: app.py (rotalar), db.py (SQLite bağlantısı ve şema), schema.sql, requirements.txt.

Tablo: futbolcu(id INTEGER PRIMARY KEY AUTOINCREMENT, ad TEXT NOT NULL, takim TEXT NOT NULL, forma_no INTEGER, olusturma TEXT DEFAULT CURRENT_TIMESTAMP).

Endpoint'ler:
- GET / -> API adı ve endpoint listesi, 200
- GET /api/futbolcular -> tüm kayıtlar (dizi), ?q= ile adda büyük/küçük harf duyarsız arama, q boşsa hepsi, 200
- GET /api/futbolcular/&lt;id&gt; -> 200 / 404
- POST /api/futbolcular -> 201 / 400
- PUT /api/futbolcular/&lt;id&gt; -> 200 / 400 / 404
- DELETE /api/futbolcular/&lt;id&gt; -> 204 / 404

Kurallar: sqlite3 modülü kullan, bağlantılar düzgün kapansın, test için ayrı veritabanı yolu verilebilsin (create_app(db_path) yapısı), tüm yanıtlar JSON, hatalar {"hata": "açıklama"} formatında. Kod okunabilir, anlamlı isimli ve fonksiyonlara bölünmüş olsun. Türkçe yorum satırları ekle.

- **Yanıt özeti:** Copilot app.py, db.py, schema.sql ve requirements.txt dosyalarını oluşturdu. Kendi ortamında Python olmadığı için çalıştırıp test edemediğini söyledi.
- **Karar:** Kabul edildi.
- **Gerekçe:** Kodu kendi bilgisayarımda çalıştırdım, GET / yanıtında API adı ve endpoint listesi geldi. Şartnamedeki yapıya uygun olduğu için değiştirmedim.

## Prompt 2: Doğrulama ve hata yönetimi

- **Tarih:** 14.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** Alan doğrulaması ve JSON formatında hata yönetimi eklemek.
- **Prompt (tam metin):**

Mevcut Flask API'me doğrulama ekle: ad zorunlu ve en fazla 200 karakter, takim zorunlu, forma_no isteğe bağlı ama 1 ile 99 arasında tamsayı olmalı. Bozuk JSON, eksik veya hatalı alan 400 dönsün. Var olmayan id 404 dönsün. 404, 405 ve beklenmeyen 500 hataları için errorhandler ekle; hepsi {"hata": "..."} JSON formatında olsun. Doğrulamayı ayrı bir fonksiyona koy.

- **Yanıt özeti:** Copilot app.py dosyasını güncelledi. ad ve takim zorunlu (ad en fazla 200 karakter), forma_no isteğe bağlı ve gönderilirse 1-99 arası tamsayı. Bozuk JSON ve geçersiz alanlar 400, var olmayan id 404 döndürüyor. 404, 405 ve 500 hataları {"hata": "..."} formatında. Flask test istemcisiyle kendi kontrollerini yaptığını belirtti.
- **Karar:** Kabul edildi.
- **Gerekçe:** İstediğim tüm doğrulama kuralları ve hata kodları uygulanmış. Sonradan curl ile kendim de denedim: eksik ad 400, olmayan id 404 döndü, hata yanıtları JSON formatında.

## Prompt 3: pytest testleri

- **Tarih:** 14.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** T1-T10 senaryolarını pytest testleri olarak yazdırmak.
- **Prompt (tam metin):**

tests/ klasöründe pytest ile 10 test yaz. Her test geçici bir test veritabanı kullansın (tmp_path ile), gerçek veriye dokunmasın. Senaryolar:
T1 veri yokken GET /api/futbolcular -> 200 ve boş dizi
T2 geçerli POST -> 201, yanıtta id ve kayıt bilgisi
T3 ad olmadan POST -> 400 ve JSON hata
T4 GET /api/futbolcular/9999 -> 404
T5 PUT ile takim değiştir, sonra GET ile değişikliği doğrula
T6 DELETE -> 204, sonra aynı id GET -> 404
T7 ?q= ile adın parçasını büyük/küçük harf karıştırarak ara, sadece eşleşenler dönsün
T8 uygulamayı aynı DB dosyasıyla yeniden oluştur, kayıtlar korunmuş olsun
T9 bozuk JSON ile POST -> 400
T10 GET / -> 200, API adı ve endpoint listesi
Test fonksiyonlarına T1..T10 numaralı anlamlı isimler ver.

- **Yanıt özeti:** Copilot tests/test_app.py dosyasına T1-T10 testlerini ekledi. Her test kendi tmp_path veritabanını kullanıyor. T8'de aynı geçici veritabanı, uygulama yeniden oluşturulunca korunuyor. Kendi çalıştırmasında 10 test geçti.
- **Karar:** Kabul edildi.
- **Gerekçe:** Şartnamedeki T1-T10 senaryolarının hepsi karşılanıyor. Testleri kendi bilgisayarımda da çalıştırdım, 10 test geçti.

## Prompt 4: Dokümanlar

- **Tarih:** 14.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** README.md ve TEST_NOTLARI.md dosyalarını oluşturmak.
- **Prompt (tam metin):**

Projem için Türkçe şunları hazırla:
1) README.md: proje amacı (futbolcu kayıt API'si, hedef kullanıcı: amatör lig yöneticileri), kurulum (pip install -r requirements.txt), çalıştırma (python app.py), test (python -m pytest), endpoint tablosu, GitHub bağlantısı için boş yer.
2) TEST_NOTLARI.md: T1-T10 için tablo (No, test girdisi, beklenen sonuç, gerçekleşen sonuç, geçti/kaldı). Gerçekleşen sonuç sütununu beklenen sonuçla aynı doldur, hepsi için "Geçti" yaz.
3) .gitignore (.env, __pycache__, *.db, .pytest_cache dahil).

- **Yanıt özeti:** Copilot README.md ve TEST_NOTLARI.md dosyalarını Türkçe oluşturdu. .gitignore zaten gerekli girdileri içerdiği için değiştirmedi.
- **Karar:** Kabul edildi.
- **Gerekçe:** İstenen içerikler eksiksiz. .gitignore'u daha önce kendim oluşturmuştum, değişiklik gerekmedi. GitHub bağlantısını kendim ekledim.

## Prompt 5: Hata ayıklama

- **Tarih:** 14.12.2026
- **Araç:** GitHub Copilot
- **Amaç:** `pytest` komutunda aldığım import hatasının nedenini bulmak ve çözmek.
- **Prompt (tam metin):**

Projemde testleri çalıştırmak için terminale pytest yazınca şu hatayı alıyorum:

ERROR collecting tests/test_app.py
ImportError while importing test module 'tests/test_app.py'.
tests\test_app.py:3: in &lt;module&gt;
    from app import create_app
E   ModuleNotFoundError: No module named 'app'

Ama python -m pytest yazınca testler geçiyor. Python 3.12 ve Windows kullanıyorum. Hatanın nedenini açıkla ve düz pytest komutunun da çalışması için kalıcı bir düzeltme yap.

- **Yanıt özeti:** Copilot, düz `pytest` komutunda proje kök dizininin Python'un modül arama yoluna eklenmediğini, `python -m pytest`'in ise bulunduğu dizini eklediği için çalıştığını açıkladı. Kalıcı çözüm olarak `pytest.ini` ekledi (`pythonpath = .` ve `testpaths = tests`). `pytest` ve `python -m pytest` ile 10 testin geçtiğini belirtti.
- **Karar:** Kabul edildi.
- **Gerekçe:** Açıklama gerçek hata çıktısıyla uyuşuyor. Çözüm küçük ve yan etkisiz, tek bir ayar dosyası. Düzeltmeden sonra `pytest` komutunu kendim çalıştırıp doğruladım.

## Kod açıklamaları

### 1. POST route'u (app.py)

```python
@app.post("/api/futbolcular")
def create_player():
    player_data, error = validate_player_data(request.get_json(silent=True))
    if error:
        return jsonify({"hata": error}), 400

    database = get_db()
    cursor = database.execute(
        "INSERT INTO futbolcu (ad, takim, forma_no) VALUES (?, ?, ?)",
        (player_data["ad"], player_data["takim"], player_data["forma_no"]),
    )
    database.commit()
    player = database.execute(
        "SELECT * FROM futbolcu WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()
    return jsonify(player_to_dict(player)), 201
```

Bu fonksiyon `/api/futbolcular` adresine gelen POST isteğini karşılayıp önce `request.get_json(silent=True)` ile gövdedeki JSON verisini alıyor ve `validate_player_data` fonksiyonundan geçiriyor (`silent=True` olduğu için bozuk JSON gelse bile kod hata fırlatıp çökmüyor). Doğrulamadan bir hata dönerse veritabanına hiç dokunmadan işlemi kesiyor ve istemciye 400 durum koduyla `{"hata": ...}` şeklinde JSON hata mesajı gönderiyor. Veri sorunsuzsa `get_db()` ile SQLite bağlantısını açıp `?` yer tutucularıyla `futbolcu` tablosuna `ad`, `takim` ve `forma_no` bilgilerini ekliyor, ardından `commit()` diyerek kaydı kalıcı hâle getiriyor. Sonrasında `cursor.lastrowid` üzerinden yeni oluşan kaydın `id` değerini alıp `SELECT` sorgusuyla kaydı tüm alanlarıyla (otomatik atanan `id` ve `olusturma` dahil) veritabanından geri okuyor. En sonunda da `player_to_dict` ile bu veriyi sözlüğe çevirip JSON formatında ve 201 durum koduyla istemciye döndürüyor.

### 2. Bir doğrulama koşulu (app.py)

```python
if len(name) > 200:
    return None, "'ad' alanı en fazla 200 karakter olabilir."
```

Bu satırda kullanıcıdan gelen `ad` alanının (kodda `name`) 200 karakteri geçip geçmediğine bakılıyor. Eğer 200'den uzunsa veri olarak `None`, ikinci değer olarak da `"'ad' alanı en fazla 200 karakter olabilir."` mesajı döndürülüyor. Route fonksiyonu da bu hata mesajını görünce veritabanına hiçbir şey kaydetmeden işlemi durduruyor ve istemciye 400 durum koduyla `{"hata": "'ad' alanı en fazla 200 karakter olabilir."}` şeklinde bir JSON yanıtı dönüyor.
