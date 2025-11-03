# Yerel Video Oynatıcı

Bu basit Flask uygulaması, bilgisayarınızdaki yerel bir klasörde bulunan video dosyalarını tarayıcınızda listelemenizi ve oynatmanızı sağlar.

## Kurulum

1.  **Python'un kurulu olduğundan emin olun:** Bu uygulamayı çalıştırmak için sisteminizde Python 3'ün kurulu olması gerekir.

2.  **Gerekli kütüphaneyi kurun:** Uygulamanın çalışması için Flask kütüphanesine ihtiyaç vardır. Aşağıdaki komutla kurabilirsiniz:
    ```bash
    pip install Flask
    ```

## Nasıl Çalıştırılır?

1.  **Uygulamayı başlatın:** Uygulamayı çalıştırmak için terminalde aşağıdaki komutu kullanın. Bu komutu çalıştırmadan önce `VIDEO_DIR` ortam değişkenini, videolarınızın bulunduğu klasörün yolu ile değiştirin.

    **macOS/Linux için:**
    ```bash
    VIDEO_DIR="/Volumes/KINGSTON/HAHH.H" python app.py
    ```

    **Windows için:**
    ```bash
    set VIDEO_DIR="C:\Yol\Videolarim"
    python app.py
    ```

2.  **Tarayıcınızda açın:** Uygulama çalışmaya başladığında, terminalde aşağıdaki gibi bir çıktı göreceksiniz:
    ```
     * Running on http://127.0.0.1:5001
    ```
    Bu adresi kopyalayıp web tarayıcınıza yapıştırarak video listenize ulaşabilirsiniz.

3.  **Videoları Oynatın:** Açılan sayfada, belirttiğiniz klasördeki tüm `.mp4`, `.avi` ve `.mkv` uzantılı videolar listelenecektir. Oynatmak için bir videonun üzerine tıklamanız yeterlidir.
