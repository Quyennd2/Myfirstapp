MY FIRST APP
Chạy thử trên máy tính có Python 3.11:
  python -m pip install kivy==2.3.1
  python main.py

Tạo APK trên Linux hoặc Ubuntu trong WSL2:
  Cài môi trường Buildozer theo https://buildozer.readthedocs.io/en/latest/installation.html
  Giải nén dự án trong thư mục cá nhân của Ubuntu.
  Mở terminal tại thư mục chứa buildozer.spec rồi chạy:
  buildozer android debug
  Lần đầu cần Internet để tải Android SDK, NDK và các thư viện.
  Chép tệp .apk trong thư mục bin/ sang điện thoại Android rồi mở để cài đặt.
