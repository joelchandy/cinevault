from flask import *
from database import *



public=Blueprint('public',__name__)

@public.route('/')

def home():
	return render_template('home.html')



@public.route('/login', methods=['post', 'get'])
def login():
    if 'submit' in request.form:
        username = request.form['uname']
        password = request.form['password']
        o = "select * from login where username='%s' and password='%s'" % (username, password)
        res = select(o)

        if res:
            session['login_id'] = res[0]['login_id']

            if res[0]['usertype'] == 'admin':
                return redirect(url_for('admin.admin_home'))


            elif res[0]['usertype'] == 'user':
                s = "select * from user where login_id='%s'" % (session['login_id'])
                res2 = select(s)
                if res2:
                    session['user_id'] = res2[0]['user_id']
                return redirect(url_for('user.user_home'))

    return render_template('login.html')






@public.route('/user_registration',methods=['post','get'])
def user_registration():
	if 'submit' in request.form:
		fname=request.form['fname']
		lname=request.form['lname']
		place=request.form['place']
		phone=request.form['phone']
		email=request.form['email']
		uname=request.form['uname']
		password=request.form['password']


		lo="insert into login values(null,'%s','%s','%s')"%(uname,password,'pending')
		lid=insert(lo)
		iu="insert into user values(null,'%s','%s','%s','%s','%s','%s')"%(lid,fname,lname,email,phone,place)
		insert(iu)
		return """<script>alert('Registration completed');window.location='/user_registration'</script>"""

	return render_template('user_registration.html')


