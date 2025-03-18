
from flask import *
from database import *

admin=Blueprint('admin',__name__)

@admin.route('/admin_home')

def admin_home():
	return render_template('admin_home.html')






@admin.route('/admin_view_user')
def admin_view_user():
    data={}
    rt="select * from user inner join login using(login_id)"
    data['view']=select(rt)    
    
    if 'action' in request.args:
        action=request.args['action']
        sid=request.args['sid']
        
    else:
        action=None
        
    if action=='accept':
       up="update login set usertype='%s' where login_id='%s'"%('user',sid)
       update(up)
       flash("accepted")
    if action=='reject':
       j="delete from login where login_id='%s'"%(sid)
       delete(j)
       k="delete from user where login_id='%s'"%(sid)
       delete(k)
       flash("rejected")
       
    
    return render_template('admin_view_user.html',data=data)






@admin.route('/admin_send_notification',methods=['post', 'get'])

def admin_send_notification():
    data={}
    
    rt="select * from notification"
    data['view']=select(rt)  
    
  
      
    if 'sub' in request.form:
        title=request.form['title']
        des=request.form['des']
        
        
        u="insert into notification values(null,'%s','%s',curdate(),'%s')"%(title,des,'pending')
        insert(u)
        return """<script>alert(' insertion completed');window.location='/admin_send_notification'</script>"""
    
    
    
    return render_template('admin_send_notification.html',data=data)



@admin.route('/admin_add_pref',methods=['post', 'get'])

def admin_add_pref():
    data={}
    
    rt="select * from preferences"
    data['view']=select(rt)  
    
    
    if 'action' in request.args:
        action=request.args['action']
        preference_id=request.args['aid']
    else:
        action=None
        
    if action=='update':
        yui="select * from preferences where preference_id='%s'"%(preference_id)
        data['up']=select(yui)
        
    if 'up' in request.form:
        pre=request.form['pre']
        
        ion="update preferences set preferences='%s' where preference_id='%s'"%(pre,preference_id)
        update(ion)
        return """<script>alert(' Updated completed');window.location='/admin_add_pref'</script>""" 
       
    if action=='delete':
        vui="delete from preferences where preference_id='%s'"%(preference_id)
        delete(vui)
        return """<script>alert(' deletion completed');window.location='/admin_add_pref'</script>"""
    
    if 'sub' in request.form:
        pre=request.form['pre']
        
        u="insert into preferences values(null,'%s')"%(pre)
        insert(u)
        return """<script>alert(' insertion completed');window.location='/admin_add_pref'</script>"""
    
    
    
    return render_template('admin_add_pref.html',data=data)














@admin.route('/admin_manage_movie',methods=['post', 'get'])

def admin_manage_movie():
    data={}
    
    rt="select * from movie"
    data['view']=select(rt)  
    
    
    if 'action' in request.args:
        action=request.args['action']
        movie_id=request.args['aid']
    else:
        action=None
        
    if action=='update':
        yui="select * from movie where movie_id='%s'"%(movie_id)
        data['up']=select(yui)
        
    if 'up' in request.form:
        lyear=request.form['lyear']
        title=request.form['title']
        orgin=request.form['orgin']
        director=request.form['director']
        caste=request.form['caste']
        genre=request.form['genre']
        wiki_page=request.form['wiki_page']
        plot=request.form['plot']
        
        ion="update movie set release_year='%s',title='%s',origin='%s',director='%s',caste='%s',genre='%s',wiki_page='%s',plot='%s' where movie_id='%s'"%(lyear,title,orgin,director,caste,genre,wiki_page,plot,movie_id)
        update(ion)
        return """<script>alert(' Updated completed');window.location='/admin_manage_movie'</script>""" 
       
    if action=='delete':
        vui="delete from movie where movie_id='%s'"%(movie_id)
        delete(vui)
        return """<script>alert(' deletion completed');window.location='/admin_manage_movie'</script>"""
    
    if 'sub' in request.form:
        lyear=request.form['lyear']
        title=request.form['title']
        orgin=request.form['orgin']
        director=request.form['director']
        caste=request.form['caste']
        genre=request.form['genre']
        wiki_page=request.form['wiki_page']
        plot=request.form['plot']
        
        u="insert into movie values(null,'%s','%s','%s','%s','%s','%s','%s','%s')"%(lyear,title,orgin,director,caste,genre,wiki_page,plot)
        insert(u)
        return """<script>alert(' insertion completed');window.location='/admin_manage_movie'</script>"""
    
    
    
    return render_template('admin_manage_movie.html',data=data)









@admin.route('/admin_view_complaint')
def admin_view_complaint():
    data={}
    rt="select * from complaint inner join user using(user_id)"
    data['view']=select(rt)    
    



    return render_template('admin_view_complaint.html',data=data)





@admin.route('/admin_send_reply',methods=['post', 'get'])

def admin_send_reply():
    data={}
    
    fid=request.args['fid']
    

        
    if 'sub' in request.form:
        reply=request.form['reply']
      
       
        
        ion="update complaint set reply='%s' where complaint_id='%s'"%(reply,fid)
        update(ion)
        return """<script>alert('Updated completed');window.location='/admin_view_complaint'</script>""" 
  
    
    return render_template('admin_send_reply.html',data=data)






@admin.route('/admin_view_rating')
def admin_view_rating():
	data={}
	
	
	q="SELECT *,CONCAT(`fname`,' ',`lname`)AS uname FROM `rating` INNER JOIN `user` USING(`user_id`) "
	res=select(q)
	data['rate']=res
	return render_template('admin_view_rating.html',data=data)