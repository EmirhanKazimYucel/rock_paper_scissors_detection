# ✊✋✌️ Taş-Kağıt-Makas Tespiti (Rock Paper Scissors Detection)

![YOLO Version](https://img.shields.io/badge/YOLO-v11-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

Bu proje, **Ultralytics YOLOv11** mimarisi kullanılarak geliştirilmiş bir nesne tespit (object detection) modelidir. Model, görüntülerdeki ve video akışlarındaki el hareketlerini **Taş (Rock)**, **Kağıt (Paper)** ve **Makas (Scissors)** olarak sınıflandırmak ve konumlarını belirlemek üzere eğitilmiştir.

## 📂 Proje İçeriği

* **`best.pt`**: Eğitilmiş YOLOv11s (small) model ağırlıkları. En iyi performansı veren epoch sonuçlarıdır.
* **`main.py`**: Modelin basit bir şekilde nasıl çalıştırılacağını, görüntü üzerinde çıkarım (inference) yapılacağını ve sonuçların nasıl gösterileceğini içeren Python betiği.

## 🚀 Özellikler

* **Yüksek Doğruluk:** YOLOv11s mimarisi sayesinde hızlı ve hassas tespit.
* **Sınıflar:** Model aşağıdaki 3 sınıfı tespit eder:
    1.  `Paper` (Kağıt ✋)
    2.  `Rock` (Taş ✊)
    3.  `Scissors` (Makas ✌️)
* **Kolay Entegrasyon:** Ultralytics kütüphanesi ile sadece birkaç satır kod ile çalıştırılabilir.

## 🛠️ Kurulum

Projeyi yerel makinenizde çalıştırmak için aşağıdaki adımları izleyin.

1.  **Repoyu klonlayın:**
    ```bash
    git clone [https://github.com/kullaniciadi/tas-kagit-makas-yolo.git](https://github.com/kullaniciadi/tas-kagit-makas-yolo.git)
    cd tas-kagit-makas-yolo
    ```

2.  **Gerekli kütüphaneleri yükleyin:**
    Bu proje temel olarak `ultralytics` kütüphanesine ihtiyaç duyar.
    ```bash
    pip install ultralytics
    ```
    *(Opsiyonel: Eğer görüntü işleme için ek kütüphaneler gerekirse `opencv-python` da yüklenebilir)*

## 💻 Kullanım

Modeli bir resim üzerinde test etmek için `main.py` dosyasını kullanabilirsiniz.

1.  Test etmek istediğiniz görseli proje klasörüne atın (örneğin: `deney2.jpg`).
2.  `main.py` dosyasını çalıştırın:

```bash
python main.py
