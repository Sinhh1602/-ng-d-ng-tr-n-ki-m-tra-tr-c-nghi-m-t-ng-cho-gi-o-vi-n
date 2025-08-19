#!/usr/bin/env python3
"""
Script khởi tạo dữ liệu mẫu cho ExamMix Pro
Chạy script này sau khi cài đặt để có dữ liệu demo
"""

from app import app, db, User, Question
from werkzeug.security import generate_password_hash
from datetime import datetime

def init_sample_data():
    with app.app_context():
        print("🔄 Đang khởi tạo dữ liệu mẫu...")
        
        # Tạo user admin nếu chưa có
        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin',
                email='admin@exammixpro.com',
                password_hash=generate_password_hash('admin123'),
                role='admin'
            )
            db.session.add(admin)
            print("✅ Đã tạo user admin")
        
        # Tạo user giáo viên mẫu
        if not User.query.filter_by(username='teacher').first():
            teacher = User(
                username='teacher',
                email='teacher@exammixpro.com',
                password_hash=generate_password_hash('teacher123'),
                role='teacher'
            )
            db.session.add(teacher)
            print("✅ Đã tạo user giáo viên")
        
        # Tạo câu hỏi mẫu nếu chưa có
        if Question.query.count() == 0:
            sample_questions = [
                {
                    'text': 'Chuyển đổi số là gì?',
                    'choice_a': 'Quá trình áp dụng công nghệ số vào mọi lĩnh vực',
                    'choice_b': 'Chỉ là việc sử dụng máy tính',
                    'choice_c': 'Chỉ là việc kết nối internet',
                    'choice_d': 'Chỉ là việc sử dụng điện thoại',
                    'answer': 'A',
                    'difficulty': 'easy',
                    'topic': 'Tổng quan chuyển đổi số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Công nghệ nào được coi là trụ cột của chuyển đổi số?',
                    'choice_a': 'Chỉ có AI',
                    'choice_b': 'Chỉ có Big Data',
                    'choice_c': 'AI, Big Data, IoT, Cloud Computing',
                    'choice_d': 'Chỉ có Blockchain',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Công nghệ số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Chính phủ số là gì?',
                    'choice_a': 'Chỉ là website của chính phủ',
                    'choice_b': 'Chỉ là ứng dụng mobile',
                    'choice_c': 'Hệ thống quản lý và cung cấp dịch vụ công trực tuyến',
                    'choice_d': 'Chỉ là email của cán bộ',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Chính phủ số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Kinh tế số bao gồm những lĩnh vực nào?',
                    'choice_a': 'Chỉ có thương mại điện tử',
                    'choice_b': 'Chỉ có thanh toán điện tử',
                    'choice_c': 'Thương mại điện tử, thanh toán điện tử, fintech, sharing economy',
                    'choice_d': 'Chỉ có fintech',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Kinh tế số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Trí tuệ nhân tạo (AI) là gì?',
                    'choice_a': 'Chỉ là robot',
                    'choice_b': 'Chỉ là chatbot',
                    'choice_c': 'Hệ thống máy tính có khả năng học và thông minh như con người',
                    'choice_d': 'Chỉ là phần mềm',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Trí tuệ nhân tạo',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Big Data có đặc điểm gì?',
                    'choice_a': 'Chỉ là dữ liệu lớn',
                    'choice_b': 'Chỉ là dữ liệu nhanh',
                    'choice_c': 'Volume (lớn), Velocity (nhanh), Variety (đa dạng), Veracity (chính xác)',
                    'choice_d': 'Chỉ là dữ liệu đa dạng',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Dữ liệu lớn',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Internet vạn vật (IoT) là gì?',
                    'choice_a': 'Chỉ là internet thông thường',
                    'choice_b': 'Chỉ là kết nối máy tính',
                    'choice_c': 'Mạng lưới các thiết bị thông minh kết nối và trao đổi dữ liệu',
                    'choice_d': 'Chỉ là wifi',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Internet vạn vật',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Điện toán đám mây (Cloud Computing) cung cấp gì?',
                    'choice_a': 'Chỉ là lưu trữ dữ liệu',
                    'choice_b': 'Chỉ là phần mềm',
                    'choice_c': 'Dịch vụ tính toán, lưu trữ, mạng lưới theo nhu cầu',
                    'choice_d': 'Chỉ là server',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Điện toán đám mây',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Blockchain có đặc điểm gì?',
                    'choice_a': 'Chỉ là tiền điện tử',
                    'choice_b': 'Chỉ là cơ sở dữ liệu',
                    'choice_c': 'Phi tập trung, minh bạch, bất biến, bảo mật cao',
                    'choice_d': 'Chỉ là mã hóa',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Blockchain',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Thực tế ảo (VR) và thực tế tăng cường (AR) khác nhau như thế nào?',
                    'choice_a': 'Không có gì khác biệt',
                    'choice_b': 'Chỉ khác về kích thước màn hình',
                    'choice_c': 'VR tạo môi trường hoàn toàn ảo, AR bổ sung thông tin ảo vào thực tế',
                    'choice_d': 'Chỉ khác về màu sắc',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Thực tế ảo',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'An toàn thông tin trong chuyển đổi số bao gồm những gì?',
                    'choice_a': 'Chỉ là mật khẩu mạnh',
                    'choice_b': 'Chỉ là antivirus',
                    'choice_c': 'Bảo mật dữ liệu, xác thực, mã hóa, phòng chống tấn công mạng',
                    'choice_d': 'Chỉ là firewall',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'An toàn, bảo mật thông tin',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Chuyển đổi số trong giáo dục mang lại lợi ích gì?',
                    'choice_a': 'Chỉ là tiết kiệm giấy',
                    'choice_b': 'Chỉ là học online',
                    'choice_c': 'Học tập mọi lúc mọi nơi, cá nhân hóa, tương tác cao, tiết kiệm chi phí',
                    'choice_d': 'Chỉ là giảm tải cho giáo viên',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Chuyển đổi số trong giáo dục',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Hạ tầng số bao gồm những gì?',
                    'choice_a': 'Chỉ là đường truyền internet',
                    'choice_b': 'Chỉ là máy chủ',
                    'choice_c': 'Đường truyền, trung tâm dữ liệu, hệ thống điện toán, bảo mật',
                    'choice_d': 'Chỉ là wifi công cộng',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Hạ tầng số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Xã hội số có đặc điểm gì?',
                    'choice_a': 'Chỉ là mạng xã hội',
                    'choice_b': 'Chỉ là tin tức online',
                    'choice_c': 'Kết nối cộng đồng, chia sẻ thông tin, tham gia dân chủ, dịch vụ công trực tuyến',
                    'choice_d': 'Chỉ là giải trí',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Xã hội số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Quy trình chuyển đổi số gồm mấy bước chính?',
                    'choice_a': '2 bước',
                    'choice_b': '3 bước',
                    'choice_c': '4 bước: Đánh giá, Lập kế hoạch, Thực hiện, Đánh giá và cải tiến',
                    'choice_d': '5 bước',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Tổng quan chuyển đổi số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Thách thức lớn nhất của chuyển đổi số là gì?',
                    'choice_a': 'Chỉ là chi phí cao',
                    'choice_b': 'Chỉ là thiếu nhân lực',
                    'choice_c': 'Thay đổi tư duy, văn hóa tổ chức, đào tạo nhân lực, bảo mật thông tin',
                    'choice_d': 'Chỉ là thiếu công nghệ',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Tổng quan chuyển đổi số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Lợi ích của chuyển đổi số đối với doanh nghiệp?',
                    'choice_a': 'Chỉ là giảm chi phí',
                    'choice_b': 'Chỉ là tăng hiệu quả',
                    'choice_c': 'Tăng hiệu quả, giảm chi phí, cải thiện trải nghiệm khách hàng, tăng tính cạnh tranh',
                    'choice_d': 'Chỉ là tự động hóa',
                    'answer': 'C',
                    'difficulty': 'medium',
                    'topic': 'Kinh tế số',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Vai trò của dữ liệu trong chuyển đổi số?',
                    'choice_a': 'Chỉ là lưu trữ thông tin',
                    'choice_b': 'Chỉ là báo cáo',
                    'choice_c': 'Tài nguyên chiến lược, cơ sở ra quyết định, tạo giá trị mới',
                    'choice_d': 'Chỉ là backup',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Dữ liệu lớn',
                    'subject': 'Chuyển đổi số'
                },
                {
                    'text': 'Xu hướng chuyển đổi số trong tương lai?',
                    'choice_a': 'Chỉ là AI',
                    'choice_b': 'Chỉ là IoT',
                    'choice_c': 'AI phổ cập, IoT toàn cầu, edge computing, quantum computing, 6G',
                    'choice_d': 'Chỉ là blockchain',
                    'answer': 'C',
                    'difficulty': 'hard',
                    'topic': 'Tổng quan chuyển đổi số',
                    'subject': 'Chuyển đổi số'
                }
            ]
            
            for i, q_data in enumerate(sample_questions):
                question = Question(
                    text=q_data['text'],
                    choice_a=q_data['choice_a'],
                    choice_b=q_data['choice_b'],
                    choice_c=q_data['choice_c'],
                    choice_d=q_data['choice_d'],
                    answer=q_data['answer'],
                    difficulty=q_data['difficulty'],
                    subject=q_data['subject'],
                    topic=q_data['topic'],
                    created_by=1  # admin user
                )
                db.session.add(question)
            
            print(f"✅ Đã tạo {len(sample_questions)} câu hỏi mẫu")
        
        # Commit tất cả thay đổi
        db.session.commit()
        print("🎉 Khởi tạo dữ liệu mẫu hoàn tất!")
        print("\n📋 Thông tin đăng nhập:")
        print("   👤 Admin: username=admin, password=admin123")
        print("   👨‍🏫 Teacher: username=teacher, password=teacher123")
        print("\n🚀 Khởi động ứng dụng với: python app.py")

if __name__ == '__main__':
    init_sample_data() 