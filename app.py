from flask import Flask, render_template  #Flask가 class

app=Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')

if __name__=='__main__':
    app.run(debug=True)

    from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# 이 부분을 추가하세요!
@app.route('/location')
def location():
    return render_template('location.html')

if __name__ == '__main__':
    app.run(debug=True)