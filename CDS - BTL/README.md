# ExamMix Pro - Hệ thống trộn đề thi thông minh

## 📚 Mô tả

**ExamMix Pro** là một ứng dụng web hiện đại được thiết kế đặc biệt cho giáo viên môn **Chuyển đổi số**. Hệ thống giúp giáo viên quản lý câu hỏi trắc nghiệm, tự động trộn đề thi, xuất PDF và chấm điểm một cách hiệu quả.

## ✨ Tính năng chính

### 🎯 Quản lý câu hỏi
- Thêm, chỉnh sửa, xóa câu hỏi trắc nghiệm
- Phân loại theo chủ đề và độ khó
- Hỗ trợ đầy đủ các chủ đề môn Chuyển đổi số:
  - Tổng quan chuyển đổi số
  - Công nghệ số
  - Chính phủ số
  - Kinh tế số
  - Xã hội số
  - Hạ tầng số
  - An toàn, bảo mật thông tin
  - Trí tuệ nhân tạo (AI)
  - Dữ liệu lớn (Big Data)
  - Internet vạn vật (IoT)
  - Điện toán đám mây
  - Blockchain
  - Thực tế ảo (VR/AR)

### 🔄 Trộn đề thi thông minh
- Tự động trộn câu hỏi theo yêu cầu
- Tùy chỉnh số lượng câu hỏi
- Phân bố độ khó theo tỷ lệ
- Lọc theo chủ đề cụ thể
- Thuật toán trộn đa dạng

### 📄 Xuất đề thi
- Tạo PDF chuyên nghiệp
- Giao diện đẹp mắt, dễ in ấn
- Tùy chọn hiển thị đáp án
- Định dạng chuẩn cho giáo dục

### 📊 Chấm điểm tự động
- Upload kết quả qua file CSV
- Chấm điểm tự động với độ chính xác cao
- Tạo báo cáo chi tiết
- Thống kê kết quả trực quan

### 🎨 Giao diện hiện đại
- Thiết kế "siêu vip pro" với glassmorphism
- Responsive design cho mọi thiết bị
- Font Poppins hiện đại
- Hiệu ứng animation mượt mà
- Gradient và shadow đẹp mắt

## 🚀 Cài đặt và chạy

### Yêu cầu hệ thống
- Python 3.7+
- pip (Python package manager)

### Bước 1: Clone repository
```bash
git clone <repository-url>
cd exam-mix-pro
```

### Bước 2: Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### Bước 3: Chạy ứng dụng
```bash
python app.py
```

### Bước 4: Truy cập ứng dụng
Mở trình duyệt và truy cập: `http://localhost:5000`

## 🔑 Thông tin đăng nhập mặc định

- **Tên đăng nhập:** `admin`
- **Mật khẩu:** `admin123`

## 📁 Cấu trúc thư mục

```
exam-mix-pro/
├── app.py                 # File chính của ứng dụng Flask
├── requirements.txt       # Danh sách thư viện Python
├── exam_tool.py          # Tool cũ (có thể xóa)
├── templates/            # Thư mục chứa HTML templates
│   ├── base.html        # Template cơ sở
│   ├── index.html       # Trang chủ
│   ├── login.html       # Trang đăng nhập
│   ├── dashboard.html   # Dashboard chính
│   ├── add_question.html # Thêm câu hỏi
│   ├── questions.html   # Quản lý câu hỏi
│   ├── generate_exam.html # Tạo đề thi
│   ├── exams.html       # Quản lý đề thi
│   ├── results.html     # Kết quả thi
│   ├── upload_results.html # Upload kết quả
│   ├── 404.html         # Trang lỗi 404
│   └── 500.html         # Trang lỗi 500
└── README.md            # File hướng dẫn này
```

## 🎯 Hướng dẫn sử dụng

### 1. Thêm câu hỏi
1. Đăng nhập vào hệ thống
2. Vào menu "Câu hỏi" → "Thêm câu hỏi mới"
3. Điền đầy đủ thông tin:
   - Nội dung câu hỏi
   - 4 lựa chọn A, B, C, D
   - Đáp án đúng
   - Độ khó (Dễ/Trung bình/Khó)
   - Chủ đề
4. Nhấn "Lưu câu hỏi"

### 2. Tạo đề thi
1. Vào menu "Đề thi" → "Tạo đề thi mới"
2. Cấu hình:
   - Số lượng câu hỏi
   - Chủ đề (hoặc để "Tất cả")
   - Phân bố độ khó
   - Tùy chọn nâng cao
3. Nhấn "Tạo đề thi ngay"

### 3. Xuất PDF
1. Vào menu "Đề thi"
2. Tìm đề thi cần xuất
3. Nhấn nút "Xuất PDF" (biểu tượng download)
4. File PDF sẽ được tải về

### 4. Chấm điểm
1. Chuẩn bị file CSV với định dạng:
   ```
   student_id,student_name,q1,q2,q3,q4,q5
   HS001,Nguyễn Văn A,A,B,C,D,A
   HS002,Trần Thị B,B,A,D,C,B
   ```
2. Vào menu "Kết quả" → "Upload kết quả"
3. Chọn đề thi và upload file CSV
4. Hệ thống tự động chấm điểm

## 🛠️ Công nghệ sử dụng

### Backend
- **Flask**: Web framework chính
- **SQLAlchemy**: ORM cho database
- **Flask-Login**: Quản lý đăng nhập
- **FPDF2**: Tạo file PDF

### Frontend
- **HTML5 + CSS3**: Cấu trúc và styling
- **JavaScript**: Tương tác người dùng
- **Font Awesome**: Icons
- **Google Fonts (Poppins)**: Typography

### Database
- **SQLite**: Database nhẹ, dễ sử dụng

## 📊 Tính năng nâng cao

### Thuật toán trộn đề thi
- **Trộn ngẫu nhiên hoàn toàn**: Chọn câu hỏi ngẫu nhiên
- **Trộn cân bằng theo chủ đề**: Đảm bảo mỗi chủ đề có số câu hỏi tương đương
- **Trộn tuần tự theo độ khó**: Sắp xếp câu hỏi từ dễ đến khó

### Bộ lọc thông minh
- Lọc câu hỏi theo chủ đề, độ khó
- Tìm kiếm theo nội dung
- Phân trang hiệu quả
- Sắp xếp theo nhiều tiêu chí

### Thống kê chi tiết
- Dashboard tổng quan
- Biểu đồ phân bố điểm
- Thống kê theo chủ đề
- Báo cáo xuất sắc

## 🔒 Bảo mật

- Mã hóa mật khẩu với bcrypt
- Session management an toàn
- CSRF protection
- Input validation
- SQL injection prevention

## 🚧 Tính năng đang phát triển

- [ ] Gửi email thông báo
- [ ] Xuất kết quả Excel
- [ ] API cho mobile app
- [ ] Backup/restore database
- [ ] Multi-language support
- [ ] Advanced analytics
- [ ] Student portal

## 🤝 Đóng góp

Nếu bạn muốn đóng góp vào dự án:

1. Fork repository
2. Tạo feature branch: `git checkout -b feature/AmazingFeature`
3. Commit changes: `git commit -m 'Add some AmazingFeature'`
4. Push to branch: `git push origin feature/AmazingFeature`
5. Tạo Pull Request

## 📞 Liên hệ

- **Email**: support@exammixpro.com
- **Website**: https://exammixpro.com
- **GitHub**: https://github.com/yourusername/exam-mix-pro

## 📄 License

Dự án này được phân phối dưới giấy phép MIT. Xem file `LICENSE` để biết thêm chi tiết.

## 🙏 Lời cảm ơn

Cảm ơn tất cả những người đã đóng góp vào dự án này. Đặc biệt cảm ơn:
- Cộng đồng Flask
- Các thư viện mã nguồn mở
- Giáo viên và học sinh đã test và góp ý

---

**ExamMix Pro** - Giải pháp hoàn hảo cho giáo viên môn Chuyển đổi số! 🎓✨ 