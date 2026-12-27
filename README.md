# SHA-256 Salt (Tuzlama) Simülatörü

Her çalıştırmada kriptografik olarak güvenli rastgele salt üreterek SHA-256 hash oluşturan, parola doğrulaması yapan ve bulguları yapılandırılmış JSON formatında raporlayan Python güvenlik aracı.

## Özellikler
* `os.urandom()` ile dinamik ve benzersiz salt üretimi
* `hashlib.sha256()` ile tek yönlü özet (hash) hesaplama ve doğrulama
* Parola uzunluğu ve tuzlama güvenliği analizi (`severity` ve `oneri` çıktıları)

## Çalıştırma
`python3 salt_simulatoru.py` komutu ile çalıştırılır ve sonuçları `salt_rapor.json` dosyasına kaydeder.
