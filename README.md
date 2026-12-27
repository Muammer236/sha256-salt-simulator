# SHA-256 Salt (Tuzlama) Simülatörü (250401021)

Her çalıştırmada kriptografik olarak güvenli rastgele salt üreterek SHA-256 hash oluşturan, parola doğrulaması yapan ve bulguları yapılandırılmış JSON formatında raporlayan Python güvenlik aracı.

## Özellikler
* `os.urandom()` ile dinamik ve benzersiz salt üretimi
* `hashlib.sha256()` ile tek yönlü özet (hash) hesaplama ve doğrulama
* Parola uzunluğu ve tuzlama güvenliği analizi (`severity` ve `oneri` çıktıları)
