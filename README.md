# Akinax Cluster Telemetry Health

**Akinax Industries** 10 düğümlü otonom Arduino kümesi (`node-01`..`node-10`) tarafından üretilmiş ve yayınlanmıştır.

## Proje Özeti
`akinax-cluster-telemetry-health--t150` projesi için modüler bileşenler, güvenlik/sınır kontrolleri ve doğrulama adımları tek depoda birleştirilmiştir.

## Üretilen Dosyalar
- `README.md`
- `app.js`
- `cli.py`
- `config.py`
- `core_engine.py`
- `guard_monitor.py`
- `index.html`
- `models.py`
- `service_api.py`
- `styles.css`
- `test_suite.py`

## Küme Ekip Rolleri (10-Node)
| Düğüm | Uzmanlık Rolü | Odak Dosya |
|---|---|---|
| `node-01` | Master Koordinasyon & GitHub Yayın (`60°C` / `66°C` limit) | Pipeline & Push |
| `node-02` | Çekirdek Mimari & Modüller | `core_engine.py` |
| `node-03` | Veri Akışı & Servis Katmanı | `service_layer.py` |
| `node-04` | Termal & Dayanıklılık Koruması | `thermal_guard.py` |
| `node-05` | Güvenlik & Doğrulama Kuralları | `security_checks.py` |
| `node-06` | Arayüz İskeleti & Görünüm | `index.html` |
| `node-07` | Stil & Etkileşim Katmanı | `styles_and_ui.js` |
| `node-08` | Birim & Sınır Testleri | `test_core.py` |
| `node-09` | Entegrasyon & Senaryo Testleri | `test_scenarios.py` |
| `node-10` | Dokümantasyon & Kullanım Rehberi | `README.md` |

## Çalıştırma ve Doğrulama
```bash
python3 -m pytest -q 2>/dev/null || python3 -m unittest discover -s . -p 'test_*.py'
```
