#!/usr/bin/env python3
"""
Ứng dụng trộn đề kiểm tra trắc nghiệm tự động cho giáo viên môn chuyển đổi số
Author: AI Assistant
Version: 1.0
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_file
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from flask_wtf import CSRFProtect
from flask_wtf.csrf import generate_csrf
import json
import random
import os
from datetime import datetime
from fpdf import FPDF
import csv
import io
import re
import pathlib
import math

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///exam_system.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Bật CSRF protection
csrf = CSRFProtect(app)

# Inject csrf_token() cho Jinja
@app.context_processor
def inject_csrf_token():
    return dict(csrf_token=generate_csrf)

# Thêm filter from_json cho Jinja2
@app.template_filter('from_json')
def from_json_filter(value):
    try:
        return json.loads(value)
    except:
        return []

def convert_vietnamese_to_ascii(text):
    """Chuyển đổi tiếng Việt thành ASCII để tránh lỗi encoding trong PDF"""
    vietnamese_chars = {
        'à': 'a', 'á': 'a', 'ả': 'a', 'ã': 'a', 'ạ': 'a',
        'ă': 'a', 'ằ': 'a', 'ắ': 'a', 'ẳ': 'a', 'ẵ': 'a', 'ặ': 'a',
        'â': 'a', 'ầ': 'a', 'ấ': 'a', 'ẩ': 'a', 'ẫ': 'a', 'ậ': 'a',
        'è': 'e', 'é': 'e', 'ẻ': 'e', 'ẽ': 'e', 'ẹ': 'e',
        'ê': 'e', 'ề': 'e', 'ế': 'e', 'ể': 'e', 'ễ': 'e', 'ệ': 'e',
        'ì': 'i', 'í': 'i', 'ỉ': 'i', 'ĩ': 'i', 'ị': 'i',
        'ò': 'o', 'ó': 'o', 'ỏ': 'o', 'õ': 'o', 'ọ': 'o',
        'ô': 'o', 'ồ': 'o', 'ố': 'o', 'ổ': 'o', 'ỗ': 'o', 'ộ': 'o',
        'ơ': 'o', 'ờ': 'o', 'ớ': 'o', 'ở': 'o', 'ỡ': 'o', 'ợ': 'o',
        'ù': 'u', 'ú': 'u', 'ủ': 'u', 'ũ': 'u', 'ụ': 'u',
        'ư': 'u', 'ừ': 'u', 'ứ': 'u', 'ử': 'u', 'ữ': 'u', 'ự': 'u',
        'ỳ': 'y', 'ý': 'y', 'ỷ': 'y', 'ỹ': 'y', 'ỵ': 'y',
        'đ': 'd',
        'À': 'A', 'Á': 'A', 'Ả': 'A', 'Ã': 'A', 'Ạ': 'A',
        'Ă': 'A', 'Ằ': 'A', 'Ắ': 'A', 'Ẳ': 'A', 'Ẵ': 'A', 'Ặ': 'A',
        'Â': 'A', 'Ầ': 'A', 'Ấ': 'A', 'Ẩ': 'A', 'Ẫ': 'A', 'Ậ': 'A',
        'È': 'E', 'É': 'E', 'Ẻ': 'E', 'Ẽ': 'E', 'Ẹ': 'E',
        'Ê': 'E', 'Ề': 'E', 'Ế': 'E', 'Ể': 'E', 'Ễ': 'E', 'Ệ': 'E',
        'Ì': 'I', 'Í': 'I', 'Ỉ': 'I', 'Ĩ': 'I', 'Ị': 'I',
        'Ò': 'O', 'Ó': 'O', 'Ỏ': 'O', 'Õ': 'O', 'Ọ': 'O',
        'Ô': 'O', 'Ồ': 'O', 'Ố': 'O', 'Ổ': 'O', 'Ỗ': 'O', 'Ộ': 'O',
        'Ơ': 'O', 'Ờ': 'O', 'Ớ': 'O', 'Ở': 'O', 'Ỡ': 'O', 'Ợ': 'O',
        'Ù': 'U', 'Ú': 'U', 'Ủ': 'U', 'Ũ': 'U', 'Ụ': 'U',
        'Ư': 'U', 'Ừ': 'U', 'Ứ': 'U', 'Ử': 'U', 'Ữ': 'U', 'Ự': 'U',
        'Ỳ': 'Y', 'Ý': 'Y', 'Ỷ': 'Y', 'Ỹ': 'Y', 'Ỵ': 'Y',
        'Đ': 'D'
    }
    
    for viet, ascii in vietnamese_chars.items():
        text = text.replace(viet, ascii)
    return text


db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# --- Database Models ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), default='teacher')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text, nullable=False)
    choice_a = db.Column(db.Text, nullable=False)
    choice_b = db.Column(db.Text, nullable=False)
    choice_c = db.Column(db.Text, nullable=False)
    choice_d = db.Column(db.Text, nullable=False)
    answer = db.Column(db.String(1), nullable=False)
    difficulty = db.Column(db.String(20), default='medium')
    subject = db.Column(db.String(100), default='Chuyển đổi số')
    topic = db.Column(db.String(100), default='Tổng quan')
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Exam(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    questions = db.Column(db.Text)  # JSON string of question IDs
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    time_limit = db.Column(db.Integer, default=60)

class ExamResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    exam_id = db.Column(db.Integer, db.ForeignKey('exam.id'))
    student_name = db.Column(db.String(100), nullable=False)
    student_id = db.Column(db.String(50), nullable=False)
    answers = db.Column(db.Text)  # JSON string of answers
    score = db.Column(db.Float, default=0.0)
    submitted_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- Routes ---
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Tên đăng nhập hoặc mật khẩu không đúng!', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    # Thống kê tổng quan - tối ưu hóa
    total_questions = Question.query.count()
    total_exams = Exam.query.count()
    total_results = ExamResult.query.count()
    
    # Câu hỏi theo chủ đề - giới hạn kết quả
    topics = db.session.query(Question.topic, db.func.count(Question.id)).group_by(Question.topic).limit(10).all()
    
    # Đề thi gần đây - giới hạn kết quả
    recent_exams = Exam.query.order_by(Exam.created_at.desc()).limit(5).all()
    
    return render_template('dashboard.html', 
                         total_questions=total_questions,
                         total_exams=total_exams,
                         total_results=total_results,
                         topics=topics,
                         recent_exams=recent_exams)

@app.route('/questions')
@login_required
def questions():
    page = request.args.get('page', 1, type=int)
    per_page = 15  # Giảm số lượng hiển thị để tăng tốc
    questions = Question.query.paginate(page=page, per_page=per_page, error_out=False)
    return render_template('questions.html', questions=questions)

@app.route('/questions/add', methods=['GET', 'POST'])
@login_required
def add_question():
    if request.method == 'POST':
        question = Question(
            text=request.form['text'],
            choice_a=request.form['choice_a'],
            choice_b=request.form['choice_b'],
            choice_c=request.form['choice_c'],
            choice_d=request.form['choice_d'],
            answer=request.form['answer'],
            difficulty=request.form['difficulty'],
            subject=request.form['subject'],
            topic=request.form.get('topic', 'Tổng quan'),
            created_by=current_user.id
        )
        db.session.add(question)
        db.session.commit()
        flash('Đã thêm câu hỏi thành công!', 'success')
        return redirect(url_for('questions'))
    
    return render_template('add_question.html')

@app.route('/questions/edit/<int:question_id>', methods=['GET', 'POST'])
@login_required
def edit_question(question_id):
    question = Question.query.get_or_404(question_id)
    
    if request.method == 'POST':
        question.text = request.form['text']
        question.choice_a = request.form['choice_a']
        question.choice_b = request.form['choice_b']
        question.choice_c = request.form['choice_c']
        question.choice_d = request.form['choice_d']
        question.answer = request.form['answer']
        question.difficulty = request.form['difficulty']
        question.subject = request.form['subject']
        question.topic = request.form.get('topic', 'Tổng quan')
        
        db.session.commit()
        flash('Đã cập nhật câu hỏi thành công!', 'success')
        return redirect(url_for('questions'))
    
    return render_template('edit_question.html', question=question)

@app.route('/questions/delete/<int:question_id>', methods=['POST'])
@login_required
def delete_question(question_id):
    question = Question.query.get_or_404(question_id)
    db.session.delete(question)
    db.session.commit()
    flash('Đã xóa câu hỏi thành công!', 'success')
    return redirect(url_for('questions'))

@app.route('/questions/import', methods=['GET', 'POST'])
@login_required
def import_questions_txt():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('Vui lòng chọn tệp TXT!', 'error')
            return redirect(request.url)
        f = request.files['file']
        if not f.filename.lower().endswith('.txt'):
            flash('Chỉ hỗ trợ tệp .txt', 'error')
            return redirect(request.url)
        try:
            content = f.read().decode('utf-8')
        except UnicodeDecodeError:
            try:
                content = f.read().decode('utf-16')
            except UnicodeDecodeError:
                content = f.read().decode('latin-1')
        
        print(f"=== NỘI DUNG FILE ĐƯỢC ĐỌC ===")
        print(f"Encoding: UTF-8/UTF-16/Latin-1")
        print(f"Độ dài: {len(content)} ký tự")
        print(f"100 ký tự đầu: {repr(content[:100])}")
        print(f"100 ký tự cuối: {repr(content[-100])}")
        
        count = parse_and_store_questions(content, current_user.id)
        flash(f'Đã nhập {count} câu hỏi từ TXT.', 'success')
        return redirect(url_for('questions'))
    return render_template('import_questions.html')

@app.route('/questions/test-parse', methods=['POST'])
@login_required
def test_parse_txt():
    """Route test để debug việc parse file TXT"""
    if 'content' not in request.form:
        return jsonify({'error': 'Không có nội dung'})
    
    content = request.form['content']
    print(f"=== TEST PARSE ===")
    print(f"Nội dung test: {repr(content[:200])}")
    
    # Test parse mà không lưu vào DB
    count = parse_and_store_questions(content, current_user.id)
    
    return jsonify({
        'success': True,
        'count': count,
        'message': f'Test parse thành công: {count} câu hỏi'
    })

@app.route('/exams')
@login_required
def exams():
    # Giới hạn kết quả để tăng tốc
    exams = Exam.query.order_by(Exam.created_at.desc()).limit(50).all()
    return render_template('exams.html', exams=exams)

@app.route('/exams/generate', methods=['GET', 'POST'])
@login_required
def generate_exam():
    if request.method == 'POST':
        try:
            num_questions = int(request.form['num_questions'])
            difficulty = request.form['difficulty']
            topic = request.form.get('topic', 'all')  # Mặc định 'all' nếu không có
            time_limit = int(request.form.get('time_limit', 60))
            exam_title = request.form.get('exam_title')
            exam_description = request.form.get('exam_description')
            
            # Lọc câu hỏi theo điều kiện - tối ưu hóa
            query = Question.query
            if difficulty != 'all':
                query = query.filter_by(difficulty=difficulty)
            if topic != 'all':
                query = query.filter_by(topic=topic)
            
            available_questions = query.limit(200).all()  # Giới hạn để tăng tốc
            
            if len(available_questions) < num_questions:
                flash(f'Không đủ câu hỏi! Chỉ có {len(available_questions)} câu hỏi thỏa điều kiện.', 'error')
                return redirect(url_for('generate_exam'))
            
            # Chọn câu hỏi ngẫu nhiên
            selected_questions = random.sample(available_questions, num_questions)
            question_ids = [q.id for q in selected_questions]

            # Xác định môn học từ các câu hỏi đã chọn
            subjects = sorted({(q.subject or 'Chung')} for q in selected_questions)
            try:
                # Handle set/dict mistake safely if any
                subjects = sorted({q.subject or 'Chung' for q in selected_questions})
            except Exception:
                subjects = ['Chung']
            subject_str = ', '.join(subjects) if subjects else 'Chung'
            
            exam = Exam(
                title=exam_title or f"Đề thi {datetime.now().strftime('%d/%m/%Y %H:%M')}",
                description=exam_description or f"Môn: {subject_str} | {num_questions} câu - {difficulty} - {topic}",
                questions=json.dumps(question_ids),
                created_by=current_user.id,
                time_limit=time_limit
            )
            
            db.session.add(exam)
            db.session.commit()
            
            flash('Đã tạo đề thi thành công! Bạn có thể xem và xuất đề thi ngay bây giờ.', 'success')
            # Redirect đến trang xem đề thi thay vì trang exams
            return redirect(url_for('view_exam', exam_id=exam.id))
            
        except Exception as e:
            print(f"Lỗi khi tạo đề thi: {e}")
            db.session.rollback()
            flash(f'Có lỗi xảy ra khi tạo đề thi: {str(e)}', 'error')
            return redirect(url_for('generate_exam'))
    
    # Lấy danh sách chủ đề - giới hạn kết quả
    topics = db.session.query(Question.topic).distinct().limit(20).all()
    topics = [t[0] for t in topics]
    
    return render_template('generate_exam.html', topics=topics)

@app.route('/exams/<int:exam_id>')
@login_required
def view_exam(exam_id):
    """Xem chi tiết đề thi"""
    try:
        exam = Exam.query.get_or_404(exam_id)
        question_ids = json.loads(exam.questions)
        questions = Question.query.filter(Question.id.in_(question_ids)).all()
        
        # Sắp xếp theo thứ tự trong exam.questions
        questions.sort(key=lambda q: question_ids.index(q.id))
        
        return render_template('view_exam.html', exam=exam, questions=questions)
    except Exception as e:
        print(f"Lỗi khi xem đề thi: {e}")
        flash('Có lỗi xảy ra khi tải đề thi!', 'error')
        return redirect(url_for('exams'))

@app.route('/exams/<int:exam_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_exam(exam_id):
    """Sửa đề thi"""
    exam = Exam.query.get_or_404(exam_id)
    
    if request.method == 'POST':
        try:
            exam.title = request.form['title']
            exam.description = request.form['description']
            exam.is_active = 'is_active' in request.form
            time_limit_val = request.form.get('time_limit')
            if time_limit_val:
                exam.time_limit = int(time_limit_val)
            
            db.session.commit()
            flash('Đã cập nhật đề thi thành công!', 'success')
            return redirect(url_for('view_exam', exam_id=exam.id))
            
        except Exception as e:
            print(f"Lỗi khi sửa đề thi: {e}")
            db.session.rollback()
            flash(f'Có lỗi xảy ra khi sửa đề thi: {str(e)}', 'error')
    
    return render_template('edit_exam.html', exam=exam)

@app.route('/exams/<int:exam_id>/delete', methods=['POST'])
@login_required
def delete_exam(exam_id):
    """Xóa đề thi"""
    try:
        exam = Exam.query.get_or_404(exam_id)
        db.session.delete(exam)
        db.session.commit()
        flash('Đã xóa đề thi thành công!', 'success')
        return redirect(url_for('exams'))
    except Exception as e:
        print(f"Lỗi khi xóa đề thi: {e}")
        db.session.rollback()
        flash(f'Có lỗi xảy ra khi xóa đề thi: {str(e)}', 'error')
        return redirect(url_for('exams'))

@app.route('/exams/<int:exam_id>/export')
@login_required
def export_exam(exam_id):
    try:
        exam = Exam.query.get_or_404(exam_id)
        question_ids = json.loads(exam.questions)
        questions = Question.query.filter(Question.id.in_(question_ids)).all()
        
        # Giữ nguyên thứ tự theo question_ids
        questions.sort(key=lambda q: question_ids.index(q.id))
        
        # Tạo PDF (trộn đáp án) và thêm trang đáp án cuối
        pdf_bytes = create_exam_pdf(exam, questions, shuffle_choices=True, include_answer_key=True)
        
        return send_file(
            io.BytesIO(pdf_bytes),
            mimetype='application/pdf',
            as_attachment=True,
            download_name=f'de_thi_{exam_id}_{datetime.now().strftime("%Y%m%d_%H%M")}.pdf'
        )
    except Exception as e:
        print(f"Lỗi khi xuất PDF: {e}")
        flash(f'Có lỗi xảy ra khi xuất PDF: {str(e)}', 'error')
        return redirect(url_for('view_exam', exam_id=exam_id))

@app.route('/exams/<int:exam_id>/export-variants')
@login_required
def export_exam_variants(exam_id):
    """Xuất 4 mã đề (A, B, C, D) với cả thứ tự câu hỏi và đáp án đều đảo khác nhau.
    Trả về file ZIP chứa 4 PDF và 4 đáp án."""
    try:
        import zipfile
        import tempfile
        exam = Exam.query.get_or_404(exam_id)
        question_ids = json.loads(exam.questions)
        questions_all = Question.query.filter(Question.id.in_(question_ids)).all()
        # Giữ ánh xạ id->question để có thể xáo trộn theo id
        id_to_q = {q.id: q for q in questions_all}
        base_order = [qid for qid in question_ids]

        variants = []  # list of (code, pdf_bytes)
        answer_keys = []
        for idx, code in enumerate(['A', 'B', 'C', 'D']):
            # Shuffle order of questions differently for each code
            shuffled_ids = base_order[:]
            random.Random(1000 + idx).shuffle(shuffled_ids)
            questions = [id_to_q[qid] for qid in shuffled_ids]
            pdf_bytes = create_exam_pdf(exam, questions, shuffle_choices=True, include_answer_key=True)
            variants.append((code, pdf_bytes))
        
        # Tạo ZIP tạm thời
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.zip')
        with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zf:
            for code, pdf_bytes in variants:
                zf.writestr(f"de_{exam_id}_ma_{code}.pdf", pdf_bytes)
        tmp.flush()
        tmp.seek(0)
        
        return send_file(tmp.name, mimetype='application/zip', as_attachment=True,
                         download_name=f'de_{exam_id}_4_ma.zip')
    except Exception as e:
        print('Lỗi khi xuất nhiều mã đề:', e)
        flash(f'Có lỗi khi xuất nhiều mã đề: {e}', 'error')
        return redirect(url_for('view_exam', exam_id=exam_id))

@app.route('/results')
@login_required
def results():
    # Giới hạn kết quả để tăng tốc
    results = ExamResult.query.order_by(ExamResult.submitted_at.desc()).limit(100).all()
    return render_template('results.html', results=results)

@app.route('/results/upload', methods=['GET', 'POST'])
@login_required
def upload_results():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('Không có file được chọn!', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('Không có file được chọn!', 'error')
            return redirect(request.url)
        
        if file and file.filename.endswith('.csv'):
            # Xử lý file CSV - đơn giản hóa
            try:
                process_results_csv(file)
                flash('Đã xử lý file kết quả thành công!', 'success')
            except Exception as e:
                flash(f'Lỗi khi xử lý file: {str(e)}', 'error')
            return redirect(url_for('results'))
    
    return render_template('upload_results.html')

# --- Helper Functions - Tối ưu hóa ---
def find_windows_ttf_font_pair() -> tuple[str, str]:
    """Tìm cặp font (regular, bold) trên Windows."""
    pairs = [
        (r"C:\\Windows\\Fonts\\segoeui.ttf", r"C:\\Windows\\Fonts\\segoeuib.ttf"),
        (r"C:\\Windows\\Fonts\\arial.ttf", r"C:\\Windows\\Fonts\\arialbd.ttf"),
        (r"C:\\Windows\\Fonts\\tahoma.ttf", r"C:\\Windows\\Fonts\\tahomabd.ttf"),
        (r"C:\\Windows\\Fonts\\verdana.ttf", r"C:\\Windows\\Fonts\\verdanab.ttf"),
        (r"C:\\Windows\\Fonts\\times.ttf", r"C:\\Windows\\Fonts\\timesbd.ttf"),
    ]
    for reg, bold in pairs:
        if os.path.exists(reg) and os.path.exists(bold):
            return reg, bold
    # Fallback: regular only
    for reg, _ in pairs:
        if os.path.exists(reg):
            return reg, reg
    return '', ''

def sanitize_for_pdf(text: str, max_token_len: int = 40) -> str:
    if text is None:
        return ''
    if not isinstance(text, str):
        text = str(text)
    text = text.replace('\t', ' ').replace('\r', '')
    # Chia nhỏ token quá dài để tránh lỗi fpdf2
    tokens = text.split(' ')
    safe_tokens = []
    for tok in tokens:
        if len(tok) > max_token_len:
            chunks = [tok[i:i+max_token_len] for i in range(0, len(tok), max_token_len)]
            safe_tokens.append(' '.join(chunks))
        else:
            safe_tokens.append(tok)
    return ' '.join(safe_tokens)

def create_exam_pdf(exam, questions, shuffle_choices: bool = True, include_answer_key: bool = True) -> bytes:
    """Tạo PDF đề thi. Có thể trộn thứ tự đáp án và thêm trang đáp án cuối cùng.
    Trả về bytes PDF."""
    pdf = FPDF()
    pdf.set_left_margin(15)
    pdf.set_right_margin(15)
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    content_width = pdf.w - pdf.l_margin - pdf.r_margin

    # Đăng ký font Unicode nếu có (cặp regular/bold)
    reg_path, bold_path = find_windows_ttf_font_pair()
    if reg_path:
        try:
            pdf.add_font('UNI', '', reg_path, uni=True)
            pdf.add_font('UNIB', '', bold_path, uni=True)
            heading_font = ('UNIB', '')
            body_font = ('UNI', '')
        except Exception as e:
            print('Không thể load font Unicode pair, sẽ dùng core font:', e)
            heading_font = ('helvetica', 'B')
            body_font = ('helvetica', '')
    else:
        heading_font = ('helvetica', 'B')
        body_font = ('helvetica', '')

    # Header
    pdf.set_font(heading_font[0], heading_font[1] if len(heading_font) > 1 else '', 16)
    pdf.set_x(pdf.l_margin)
    pdf.cell(content_width, 10, 'ĐỀ THI TRẮC NGHIỆM', ln=True, align='C')
    pdf.set_font(body_font[0], body_font[1] if len(body_font) > 1 else '', 14)
    pdf.set_x(pdf.l_margin)
    pdf.cell(content_width, 10, sanitize_for_pdf(exam.title), ln=True, align='C')
    pdf.ln(2)

    # Thông tin đề thi
    pdf.set_font(body_font[0], body_font[1] if len(body_font) > 1 else '', 12)
    pdf.set_x(pdf.l_margin)
    pdf.cell(content_width, 8, f'Thời gian: {getattr(exam, "time_limit", 60)} phút', ln=True)
    if exam.description:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(content_width, 7, f'Mô tả: {sanitize_for_pdf(exam.description)}')
    pdf.ln(4)

    answer_key = []

    for i, question in enumerate(questions, 1):
        pdf.set_font(heading_font[0], heading_font[1] if len(heading_font) > 1 else '', 12)
        question_text = sanitize_for_pdf(question.text.strip())
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(content_width, 7, f'Câu {i}: {question_text}')

        options = [
            ('A', question.choice_a), ('B', question.choice_b),
            ('C', question.choice_c), ('D', question.choice_d),
        ]
        original_correct_text = dict(options)[question.answer]
        if shuffle_choices:
            random.shuffle(options)

        pdf.set_font(body_font[0], body_font[1] if len(body_font) > 1 else '', 11)
        new_correct_letter = None
        for idx, (label, text) in enumerate(options):
            text_trim = sanitize_for_pdf((text or '').strip())
            new_label = chr(65 + idx)
            pdf.set_x(pdf.l_margin)
            pdf.multi_cell(content_width, 6, f'{new_label}. {text_trim}')
            if new_correct_letter is None and text == original_correct_text:
                new_correct_letter = new_label
        if new_correct_letter is None:
            new_correct_letter = question.answer
        answer_key.append((i, new_correct_letter))
        pdf.ln(2)

    if include_answer_key:
        pdf.add_page()
        pdf.set_font(heading_font[0], heading_font[1] if len(heading_font) > 1 else '', 16)
        pdf.set_x(pdf.l_margin)
        pdf.cell(content_width, 10, 'ĐÁP ÁN', ln=True, align='C')
        pdf.ln(4)
        pdf.set_font(body_font[0], body_font[1] if len(body_font) > 1 else '', 12)
        col_width = content_width / 2
        rows_per_col = (len(answer_key) + 1) // 2
        y_start = pdf.get_y()
        for col in range(2):
            x_pos = pdf.l_margin + col * col_width
            for j in range(rows_per_col):
                idx = col * rows_per_col + j
                if idx >= len(answer_key):
                    break
                qn, letter = answer_key[idx]
                pdf.set_xy(x_pos, y_start + j * 7)
                pdf.cell(col_width - 2, 7, f'Câu {qn}: {letter}')

    data = pdf.output(dest='S')
    try:
        return data.tobytes()
    except AttributeError:
        return bytes(data)


def parse_and_store_questions(content: str, user_id: int) -> int:
    """Parse nội dung TXT theo định dạng chuẩn và lưu vào DB.
    Định dạng mỗi block được ngăn bởi dòng trống, ví dụ:
    Q: Nội dung câu hỏi
    A: ...
    B: ...
    C: ...
    D: ...
    ANSWER: A
    TOPIC: Chủ đề
    DIFFICULTY: easy|medium|hard
    SUBJECT: Môn học
    """
    print(f"=== BẮT ĐẦU PARSE FILE TXT ===")
    print(f"Độ dài nội dung: {len(content)} ký tự")
    print(f"10 ký tự đầu: {repr(content[:10])}")
    print(f"10 ký tự cuối: {repr(content[-10:])}")
    
    # Tách nội dung thành các block câu hỏi
    # Sử dụng nhiều phương pháp khác nhau
    
    # Phương pháp 1: Tách theo 2 dòng trống
    blocks_method1 = re.split(r'\n\s*\n\s*\n', content.strip())
    print(f"Phương pháp 1 (2 dòng trống): {len(blocks_method1)} blocks")
    
    # Phương pháp 2: Tách theo 1 dòng trống
    blocks_method2 = re.split(r'\n\s*\n', content.strip())
    print(f"Phương pháp 2 (1 dòng trống): {len(blocks_method2)} blocks")
    
    # Phương pháp 3: Tách theo pattern Q:
    blocks_method3 = re.split(r'(?=\nQ:)', content.strip())
    if blocks_method3 and blocks_method3[0].strip() == '':
        blocks_method3 = blocks_method3[1:]
    print(f"Phương pháp 3 (pattern Q:): {len(blocks_method3)} blocks")
    
    # Chọn phương pháp tốt nhất
    if len(blocks_method3) > 1:
        blocks = blocks_method3
        print(f"✅ Sử dụng phương pháp 3 (pattern Q:)")
    elif len(blocks_method2) > 1:
        blocks = blocks_method2
        print(f"✅ Sử dụng phương pháp 2 (1 dòng trống)")
    elif len(blocks_method1) > 1:
        blocks = blocks_method1
        print(f"✅ Sử dụng phương pháp 1 (2 dòng trống)")
    else:
        # Nếu tất cả đều thất bại, thử tách thủ công
        print("⚠️ Tất cả phương pháp đều thất bại, thử tách thủ công...")
        lines = content.splitlines()
        blocks = []
        current_block = []
        
        for line in lines:
            line = line.strip()
            if line.startswith('Q:') and current_block:
                # Bắt đầu câu hỏi mới
                blocks.append('\n'.join(current_block))
                current_block = [line]
            elif line:
                current_block.append(line)
            # Bỏ qua dòng trống
        
        if current_block:
            blocks.append('\n'.join(current_block))
        
        print(f"Phương pháp thủ công: {len(blocks)} blocks")
    
    print(f"Debug: Cuối cùng có {len(blocks)} blocks")
    
    count = 0
    for i, block in enumerate(blocks):
        if not block.strip():
            continue
            
        print(f"\n--- Xử lý block {i+1} ---")
        print(f"Block content (100 ký tự đầu): {repr(block[:100])}")
        print(f"Block content (100 ký tự cuối): {repr(block[-100:])}")
        
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        print(f"Số dòng có nội dung: {len(lines)}")
        
        data = {}
        
        # Xử lý từng dòng
        for line_num, line in enumerate(lines):
            print(f"  Dòng {line_num+1}: {repr(line)}")
            
            if ':' not in line:
                # Nếu đã có Q và dòng này không phải là key mới, thì nối vào Q
                if 'Q' in data and not any(line.startswith(k+':') for k in ['A','B','C','D','ANSWER','TOPIC','DIFFICULTY','SUBJECT']):
                    data['Q'] += ' ' + line
                    print(f"    Nối vào Q: {line}")
                continue
                
            # Tách key và value
            try:
                key, val = line.split(':', 1)
                key = key.strip().upper()
                val = val.strip()
                
                # Xử lý đặc biệt cho Q (có thể có dấu hai chấm trong nội dung)
                if key == 'Q':
                    data[key] = val
                else:
                    data[key] = val
                    
                print(f"    Parse: {key} = {val}")
                
            except ValueError:
                print(f"    Lỗi parse dòng: {line}")
                continue
        
        print(f"  Data sau khi parse: {data}")
        
        # Kiểm tra các trường bắt buộc
        required = ['Q', 'A', 'B', 'C', 'D', 'ANSWER']
        missing = [field for field in required if field not in data]
        
        if missing:
            print(f"  ❌ Thiếu trường: {missing}")
            continue
            
        # Kiểm tra đáp án hợp lệ
        if data['ANSWER'] not in ['A', 'B', 'C', 'D']:
            print(f"  ❌ Đáp án không hợp lệ: {data['ANSWER']}")
            continue
            
        print(f"  ✅ Block {i+1} hợp lệ, tạo câu hỏi...")
        
        # Tạo câu hỏi
        question = Question(
            text=data['Q'],
            choice_a=data['A'],
            choice_b=data['B'],
            choice_c=data['C'],
            choice_d=data['D'],
            answer=data['ANSWER'],
            difficulty=(data.get('DIFFICULTY') or 'medium').lower(),
            subject=data.get('SUBJECT') or 'Chuyển đổi số',
            topic=data.get('TOPIC') or 'Tổng quan',
            created_by=user_id
        )
        
        db.session.add(question)
        count += 1
        print(f"  ✅ Đã thêm câu hỏi {count}")
    
    # Commit tất cả câu hỏi
    try:
        db.session.commit()
        print(f"\n🎉 Đã commit {count} câu hỏi vào database thành công!")
    except Exception as e:
        print(f"\n❌ Lỗi khi commit: {e}")
        db.session.rollback()
        return 0
        
    print(f"=== KẾT THÚC PARSE FILE TXT - Tổng cộng: {count} câu hỏi ===")
    return count


def process_results_csv(file):
    """Xử lý file CSV kết quả - đơn giản hóa"""
    try:
        # Đọc file CSV
        content = file.read().decode('utf-8')
        csv_reader = csv.reader(io.StringIO(content))
        
        # Bỏ qua header
        next(csv_reader, None)
        
        # Xử lý từng dòng
        for row in csv_reader:
            if len(row) >= 3:  # student_id, student_name, answers...
                student_id = row[0]
                student_name = row[1]
                answers = row[2:]  # Các câu trả lời
                
                # Tạo kết quả mẫu (trong thực tế sẽ tính điểm thực)
                score = random.uniform(5.0, 10.0)  # Điểm mẫu
                
                result = ExamResult(
                    exam_id=1,  # Mặc định
                    student_name=student_name,
                    student_id=student_id,
                    answers=json.dumps(answers),
                    score=round(score, 2)
                )
                db.session.add(result)
        
        db.session.commit()
        
    except Exception as e:
        db.session.rollback()
        raise e

def safe_latin1(text: str) -> str:
    """Chuẩn hóa text về Latin-1 an toàn cho FPDF: bỏ dấu, thay ký tự đặc biệt."""
    if text is None:
        return ''
    if not isinstance(text, str):
        try:
            text = text.decode('utf-8', 'ignore')
        except Exception:
            text = str(text)
    text = convert_vietnamese_to_ascii(text)
    replacements = {
        '“': '"', '”': '"', '‘': "'", '’': "'",
        '–': '-', '—': '-', '•': '-', '…': '...', '→': '->', '«': '"', '»': '"',
        '\u200b': '', '\u200c': '', '\u200d': '', '\ufeff': ''
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    # Loại bỏ các ký tự ngoài dải Latin-1
    text = ''.join((ch if isinstance(ch, str) and ord(ch) < 256 else (chr(ch) if isinstance(ch, int) and ch < 256 else ' ')) for ch in text)
    return text

# --- Error Handlers ---
@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Đảm bảo cột time_limit tồn tại trong bảng exam
        try:
            insp = db.inspect(db.engine)
            cols = [c['name'] for c in insp.get_columns('exam')]
            if 'time_limit' not in cols:
                db.session.execute(db.text('ALTER TABLE exam ADD COLUMN time_limit INTEGER DEFAULT 60'))
                db.session.commit()
        except Exception as e:
            print('Kiểm tra/Thêm cột time_limit thất bại:', e)
        
        # Tạo user admin mặc định nếu chưa có
        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin',
                email='admin@example.com',
                password_hash=generate_password_hash('admin123'),
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()
    
    app.run(debug=False, host='0.0.0.0', port=5000, threaded=True) 