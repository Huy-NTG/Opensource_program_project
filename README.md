
# Dự án SmartDocs - Streamlit & Ollama

Dự án này sử dụng Streamlit để xây dựng giao diện người dùng và kết nối với mô hình ngôn ngữ lớn (LLM) thông qua Ollama chạy trên Docker.

## 1. Yêu cầu hệ thống
* **Python**: 3.10 hoặc 3.11 (Khuyên dùng để tránh lỗi tương thích thư viện).===> 3.12
* **Docker**: Đã cài đặt và đang chạy.
* **Git**: Để clone dự án.

---

## 2. Hướng dẫn cài đặt

### Bước 1: Clone dự án
Mở terminal và chạy lệnh:
```bash
git clone <URL_CUA_DU_AN>
cd Opensource_program_project
```

### Bước 2: Tạo và kích hoạt môi trường ảo (venv)
**Trên Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```
**Trên macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Bước 3: Cài đặt thư viện
Do một số thư viện như `torch` và `scipy` khá nặng, hãy sử dụng lệnh sau để tải nhanh hơn và tránh lỗi timeout:
```bash
pip install -r requirements.txt -i [https://pypi.tuna.tsinghua.edu.cn/simple](https://pypi.tuna.tsinghua.edu.cn/simple) --no-cache-dir --default-timeout=1000
```

---

## 3. Cấu hình Ollama (Docker)

### Bước 1: Chạy Container Ollama
Đảm bảo bạn đã chạy Ollama với cấu hình mở cổng và biến môi trường:
```bash
docker run -d -v ollama_data:/root/.ollama -p 11434:11434 --name ollama -e OLLAMA_HOST=0.0.0.0:11434 ollama/ollama
```

### Bước 2: Tải Model Qwen 2.5
Dự án này sử dụng bản `qwen2.5:1.5b`. Hãy chạy lệnh sau để tải model vào Docker:
```bash
docker exec -it ollama ollama pull qwen2.5:1.5b
```

---

## 4. Chạy ứng dụng

### Kiểm tra cấu hình trong `app.py`
Trước khi chạy, hãy đảm bảo hàm `get_llm()` trong file `app.py` trỏ đúng tên model và cổng:
```python
_llm = Ollama(model="qwen2.5:1.5b", base_url="http://localhost:11434")
```

### Khởi chạy Streamlit
Trong terminal (đã kích hoạt venv), chạy lệnh:
```bash
streamlit run app.py
```

Ứng dụng sẽ tự động mở tại địa chỉ: `http://localhost:8501`

---

## 5. Xử lý lỗi thường gặp (Troubleshooting)

* **Lỗi WinError 32:** Đóng tất cả các terminal, xóa thư mục `%temp%` và thử lại với quyền Administrator.
* **Lỗi 404 (Model Not Found):** Đảm bảo tên model trong code (`qwen2.5:1.5b`) khớp hoàn toàn với tên model khi chạy `ollama list`.
* **Lỗi Connection Refused:** Kiểm tra xem Docker đã chạy chưa bằng lệnh `docker ps`.
* **Mạng chậm khi cài thư viện:** Luôn sử dụng thêm tham số `--default-timeout=1000`.
