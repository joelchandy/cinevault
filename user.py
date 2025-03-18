
from flask import *
from database import *


user=Blueprint('user',__name__)


@user.route('/user_home')
def user_home():
    return render_template("user_home.html")




@user.route('/user_add_user_pre',methods=['post', 'get'])

def admin_add_pref():
    data={}
    
    rt="select * from user_preferences"
    data['view']=select(rt)  
    
    
    if 'action' in request.args:
        action=request.args['action']
        preference_id=request.args['aid']
    else:
        action=None
        
    if action=='update':
        yui="select * from user_preferences where user_preference_id='%s'"%(preference_id)
        data['up']=select(yui)
        
    if 'up' in request.form:
        pre=request.form['pre']
        
        ion="update user_preferences set user_prefs='%s' where user_preference_id='%s'"%(pre,preference_id)
        update(ion)
        return """<script>alert(' Updated completed');window.location='/user_add_user_pre'</script>""" 
       
    if action=='delete':
        vui="delete from user_preferences where user_preference_id='%s'"%(preference_id)
        delete(vui)
        return """<script>alert(' deletion completed');window.location='/user_add_user_pre'</script>"""
    
    if 'sub' in request.form:
        pre=request.form['pre']
        
        u="insert into user_preferences values(null,'%s','%s')"%(session['user_id'],pre)
        insert(u)
        return """<script>alert(' insertion completed');window.location='/user_add_user_pre'</script>"""
    
    
    
    return render_template('user_add_user_pre.html',data=data)







@user.route('/user_view_movie')
def user_view_movie():
    data={}
    rt="select * from movie"
    data['view']=select(rt)  
    
    
    
    if 'action' in request.args:
        action=request.args['action']
        movie_id=request.args['aid']
    else:
        action=None
        
    if action=='update':
        yui="insert into favourite values(null,'%s','%s')"%(session['user_id'],movie_id)
        insert(yui)  
        return """<script>alert(' insertion completed');window.location='/user_view_movie'</script>"""



    return render_template('user_view_movie.html',data=data)





@user.route('/user_send_complaint',methods=['post', 'get'])

def user_send_complaint():
    data={}
    
    rt="select * from complaint where user_id='%s'"%(session['user_id'])
    data['view']=select(rt)  
    
  
      
    if 'sub' in request.form:
        complaint=request.form['complaint']
        
        u="insert into complaint values(null,'%s','%s','%s',curdate())"%(session['user_id'],complaint,'pending')
        insert(u)
        return """<script>alert(' insertion completed');window.location='/user_send_complaint'</script>"""
    
    
    
    return render_template('user_send_complaint.html',data=data)






@user.route('/user_view_noti')
def user_view_noti():
    data={}
    rt="select * from notification"
    data['view']=select(rt)  
    
    
    

    return render_template('user_view_noti.html',data=data)




from textblob import TextBlob

@user.route('/user_rate_movie', methods=['POST', 'GET'])
def user_rate_movie():
    data = {}
    rid = request.args.get('rid')  # Get movie ID from URL
    data['rid'] = rid

    if 'sub' in request.form:
        rate = request.form['rating']
        rev = request.form['review']
        
        # Perform Sentiment Analysis
        sentiment = TextBlob(rev).sentiment.polarity  # Ranges from -1 to 1
        
        # Determine if Positive, Negative, or Neutral
        if sentiment > 0:
            sentiment_label = "Positive"
        elif sentiment < 0:
            sentiment_label = "Negative"
        else:
            sentiment_label = "Neutral"
        
        # Store the review along with sentiment
        i = "INSERT INTO rate_movie VALUES (NULL, '%s', '%s', '%s', '%s', CURDATE())" % (rid, rate, rev, sentiment_label)
        insert(i)

        flash("Movie rated as " + sentiment_label)
        return redirect(url_for('user.user_rate_movie', rid=rid))

    # Fetch all reviews for the movie
    y = "SELECT * FROM rate_movie WHERE movie_id='%s'" % rid
    data['view'] = select(y)

    return render_template('user_rate_movie.html', data=data)



@user.route('/user_rate',methods=['post','get'])
def user_rate():
    data={}
    
    
   
    if 'sub' in request.form:
        rate=request.form['rating']
        rev=request.form['review']
      
        i="insert into rating values(null,'%s','%s','%s',curdate()) "%(session['user_id'],rate,rev)
        insert(i)
        flash("rated")
        return redirect(url_for('user.user_rate'))
     
    y="select* from rating"
    
    data['view']=select(y)
    
   
   
    
    return render_template('user_rate.html',data=data)






@user.route('/user_view_recommanded_movie')
def user_view_recommanded_movie():
    data={}
    rt = """
    SELECT 
    m.movie_id, 
    m.title, 
    m.release_year, 
    m.genre, 
    CASE 
        WHEN avg_sentiment >= 0.5 THEN 'Positive' 
        WHEN avg_sentiment <= -0.5 THEN 'Negative' 
        ELSE 'Neutral' 
    END AS sentiment 
FROM movie m
LEFT JOIN (
    SELECT 
        movie_id, 
        AVG(
            CASE 
                WHEN `out` = 'Positive' THEN 1 
                WHEN `out` = 'Neutral' THEN 0 
                WHEN `out` = 'Negative' THEN -1 
            END
        ) AS avg_sentiment 
    FROM rate_movie 
    GROUP BY movie_id
) r ON m.movie_id = r.movie_id  
ORDER BY FIELD(sentiment, 'Positive', 'Neutral', 'Negative'), m.title ASC;
"""
    # rt="SELECT m.movie_id,m.title,m.release_year,m.genre,CASE WHEN avg_sentiment >= 0.5 THEN 'Positive' WHEN avg_sentiment <= -0.5 THEN 'Negative' ELSE 'Neutral' END AS sentiment FROM movie m LEFT JOIN (SELECT movie_id, AVG(CASE WHEN `out` = 'Positive' THEN 1 WHEN `out` = 'Neutral' THEN 0 WHEN `out` = 'Negative' THEN -1 END) AS avg_sentiment FROM rate_movie GROUP BY movie_id) r ON m.movie_id = r.movie_id ORDER BY FIELD(sentiment, 'Positive', 'Neutral', 'Negative'), -- Priority sorting m.title ASC"
    
    
    
    data['view']=select(rt)  
    
    
    
    


    return render_template('user_view_recommanded_movie.html',data=data)
