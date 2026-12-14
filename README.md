# Futbolcu Kayıt API'si

Amatör lig yöneticilerinin futbolcu kayıtlarını oluşturup yönetebilmesi için
hazırlanmış bir Flask API'sidir. Futbolcular ad, takım ve isteğe bağlı forma
numarasıyla kaydedilebilir.

## Kurulum

```bash
pip install -r requirements.txt
```

Testleri çalıştırmak için pytest kurulu değilse:

```bash
python -m pip install pytest
```

## Çalıştırma

```bash
python app.py
```

API, yerel geliştirme sunucusunda çalışır. Varsayılan SQLite veritabanı
`instance/futbolcular.db` konumunda oluşturulur.

## Test

```bash
python -m pytest
```

## API uç noktaları

| Yöntem | Uç nokta | Açıklama |
| --- | --- | --- |
| GET | `/` | API adını ve uç nokta listesini döndürür. |
| GET | `/api/futbolcular` | Tüm futbolcuları listeler. |
| GET | `/api/futbolcular?q=<ad-parçası>` | Adında arama terimi bulunan futbolcuları listeler; arama büyük/küçük harfe duyarsızdır. |
| GET | `/api/futbolcular/<id>` | Belirtilen ID'ye sahip futbolcuyu getirir. |
| POST | `/api/futbolcular` | Yeni futbolcu kaydı oluşturur. |
| PUT | `/api/futbolcular/<id>` | Belirtilen futbolcu kaydını günceller. |
| DELETE | `/api/futbolcular/<id>` | Belirtilen futbolcu kaydını siler. |

POST ve PUT JSON gövdesinde `ad` ve `takim` zorunludur. `ad` en fazla
200 karakter olabilir. `forma_no` isteğe bağlıdır; gönderilirse 1 ile 99
arasında bir tamsayı olmalıdır. Hatalı veya eksik alanlar 400, bulunamayan
kayıtlar 404 yanıtı verir.

## GitHub

GitHub deposu bağlantısı: GitHub deposu bağlantısı: https://github.com/galaxx1903/futbolcu-api
