# ELYRITH Studio

Generator klip anime dari prompt atau ilustrasi awal. Website berjalan di GitHub Pages. Model Wan 2.2 TI2V 5B berjalan di notebook GPU yang kamu kontrol. Tidak memerlukan API berbayar. Penyedia GPU bisa membatasi sesi gratis atau mengenakan biaya. Colab gratis membatasi penggunaan antarmuka web untuk generasi konten. Gunakan notebook Jupyter GPU yang mengizinkan Gradio share (misalnya mesin GPU sendiri atau sewaan). Pilih GPU NVIDIA modern dengan VRAM 24 GB atau lebih sebagai titik awal, RAM host yang cukup, dan ruang puluhan GB untuk model. Kebutuhan aktual bergantung pada runtime.

1. Ekstrak ZIP. Buat repo GitHub publik. Unggah index.html, GPU.ipynb, render.py dan README.md langsung ke root branch main.
2. Di Settings → Pages, pilih Deploy from a branch → main → /(root) → Save. Buka URL Pages setelah deployment selesai.
3. Di notebook GPU dengan Python 3.11 dan PyTorch CUDA terpasang, buka GPU.ipynb dan jalankan kedua sel. Tunggu model selesai diunduh dan salin URL publik https://….gradio.live. URL ini sementara. Siapa pun yang memegangnya bisa menggunakan GPU, jadi simpan sendiri. Notebook memerlukan akses internet untuk model dan tunnel.
4. Tempel URL di Studio. Isi prompt, lalu unggah gambar jika ingin mode gambar. Klik Buat video. Untuk mode teks, kosongkan input gambar. Unduh MP4 sebelum menutup notebook. Matikan mesin sewaan setelah selesai.
5. Alternatif tanpa Pages: buka URL Gradio langsung. Jika koneksi tunnel atau unduhan model gagal, periksa log notebook. Jika memori habis, gunakan runtime dengan lebih banyak RAM/VRAM.

Versi awal membuat 49 frame pada 16 fps (sekitar 3 detik). Gambar dipotong tengah ke 640×384 atau 384×640. Model, jumlah frame, dan resolusi dapat disunting pada sel kedua. render.py adalah salinan isi sel tersebut untuk menjalankan server sebagai skrip.
