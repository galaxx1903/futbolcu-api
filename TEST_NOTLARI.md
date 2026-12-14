# Test Notları

Testler `tmp_path` ile oluşturulan geçici SQLite veritabanlarında çalıştırıldı.
Gerçek proje veritabanına dokunulmadı.

| No | Test girdisi | Beklenen sonuç | Gerçekleşen sonuç | Geçti/Kaldı |
| --- | --- | --- | --- | --- |
| T1 | Kayıt yokken `GET /api/futbolcular` | 200 ve boş dizi (`[]`) | 200 ve boş dizi (`[]`) | Geçti |
| T2 | Geçerli `ad`, `takim` ve `forma_no` ile POST | 201; yanıtta ID ve kayıt bilgileri | 201; yanıtta ID ve kayıt bilgileri | Geçti |
| T3 | `ad` olmadan POST | 400 ve JSON hata | 400 ve JSON hata | Geçti |
| T4 | `GET /api/futbolcular/9999` | 404 | 404 | Geçti |
| T5 | PUT ile takım adını değiştir, ardından aynı kaydı GET et | 200; yeni takım adı yanıtta doğrulanır | 200; yeni takım adı yanıtta doğrulanır | Geçti |
| T6 | Kaydı DELETE et, ardından aynı ID'yi GET et | DELETE 204; GET 404 | DELETE 204; GET 404 | Geçti |
| T7 | `?q=mEsSi` ile futbolcu adının parçasını ara | Büyük/küçük harfe duyarsız arama sadece eşleşenleri döndürür | Büyük/küçük harfe duyarsız arama sadece eşleşenleri döndürür | Geçti |
| T8 | Aynı geçici DB dosyasıyla uygulamayı yeniden oluştur ve kaydı getir | Kayıt korunur ve GET 200 döner | Kayıt korunur ve GET 200 döner | Geçti |
| T9 | Bozuk JSON (`{`) ile POST | 400 ve JSON hata | 400 ve JSON hata | Geçti |
| T10 | `GET /` | 200; API adı ve uç nokta listesi döner | 200; API adı ve uç nokta listesi döner | Geçti |
