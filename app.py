from flask import Flask,render_template,request,redirect,url_for,flash,make_response,session
from werkzeug.utils import secure_filename
import os
app = Flask(__name__)
app.secret_key = 'secret123'
app.config['UPLOAD_FOLDER'] = 'uploads'
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])
@app.route('/')
def home():
    '''
    home page route
    render the home.html template
    '''
    return render_template('home.html')
@app.route('/hello/<name>')
def hello(name):
    '''
    varaible route exmple
    '''
    return f"Hello {name}, welcome to FLASK!"
@app.route('/login', methods=['GET', 'POST'])
def login():
    '''
    login route to handle GET and POST requests
    '''
    if request.method == 'POST':
        username = request.form['username']#retrieve username from fore input
        session['user'] = username #store username in session
        flash('Login Successful!') #display flash message for succesful login\
        return redirect(url_for('dashboard'))
    return render_template('login.html')
#...................dashboard route....................
@app.route('/dashboard')
def dashboard():
    '''
    dasboard route exmple
    '''
    user = session.get('user')
    return render_template('dashboard.html', user=user)
#.........Logout route.............
@app.route('/logout')
def logout():
    '''
    logout route exmple
    '''
    session.pop('user', None) #remove user data from session
    flash('Logout Successful!') #show logout message
    return redirect(url_for('home'))#return to home page
#............set cookies............
@app.route('/set-cookie')
def set_cookie():
    '''
    set a browser cookie
    '''
    response = make_response("cookie has been set") #create response object
    response.set_cookie('course','Flask')#store cookie in user's browser
    return response
#..........get cookie route...........
@app.route('/get-cookie')
def get_cookie():
    '''
    retrieve a broswer cookies
    '''
    course = request.cookies.get('course')
    return f"cookie value is: {course}"
#....... file upload route..........
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    '''
    file upload route
    '''
    if request.method == 'POST':#get file from uploaded form
        file = request.files.get('file')
        if not file or file.filename =="": #check if a file was uploaded
            flash('No file part', 'error') #display error flash message
            return redirect(url_for('upload'))
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
        flash('File successfully uploaded', 'success')
        return redirect(url_for('upload'))
    return render_template("upload.html")
#............error handler.............
@app.errorhandler(404)
def page_not_found(e):
    '''
    custom 404 error page
    '''
    return render_template('404.html')
#................main server..........
if __name__ == '__main__':
    '''
    run flask development server with debug mode enabled
    '''
    app.run(debug=True)