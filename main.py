from flask import Flask, render_template, request
from models import Job
from logic import schedule_with_preemption

app = Flask(__name__)
# Nơi lưu trữ tạm thời các công việc đã nhập
storage = []

@app.route('/', methods=['GET', 'POST'])
def index():
    global storage
    if request.method == 'POST':
        if 'clear' in request.form:
            storage = []
        else:
            name = request.form.get('name')
            start = request.form.get('start')
            end = request.form.get('end')
            if name and start and end:
                storage.append(Job(name, start, end))

    # Gọi logic để tự động tách lịch
    optimized_list = schedule_with_preemption(storage)
    return render_template('index.html', schedule=optimized_list)

if __name__ == '__main__':
    app.run(debug=True)