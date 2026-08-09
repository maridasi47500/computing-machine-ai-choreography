from flask import Flask, render_template, request, session
import os
from yourappdb import query_db, get_db
from flask import g

app = Flask(__name__)
app.secret_key="any string"
def init_db():
    with app.app_context():
        db = get_db()
        with app.open_resource('schema.sql', mode='r') as f:
            db.cursor().executescript(f.read())
        db.commit()
init_db()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def hello_world():
    user = query_db('select * from contacts')
    the_username = "anonyme"
    one_user = query_db('select * from contacts where first_name = ?',
                [the_username], one=True)
    return render_template("hey.html", users=user, one_user=one_user, the_title="my title")
@app.route("/add_one_user", methods=["GET","POST"])
def add_one_user():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescountry= query_db("select * from country")

        one_user = query_db("insert into user (username,country_id,phone,email,password) values (:username,:country_id,:phone,:email,:password)",hey)
        user = query_db('select * from user')

        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        session["current_user_id"]=last_user["id"]
        for x in ['username','country_id','phone','email','password']:
            session[x]=hey[x]


        return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


    touslescountry= query_db("select * from country")

    user = query_db('select * from user')
    one_user = query_db("select * from user limit 1", one=True)
    return render_template("userform.html", users=user, one_user=one_user, the_title="add new user", touslescountry=touslescountry)


@app.route("/user_sign_out", methods=["GET","POST"])
def user_sign_out():
    if request.method == 'POST':
        session["current_user_id"]=""
        for x in ['username','country_id','phone','email','password']:
            session[x]=""
        return redirect("/")


@app.route("/user_log_in", methods=["GET","POST"])
def user_login():
    if request.method == 'POST':
        hey=request.form
        last_user = query_db("select * from user where email = ? and password = ?",[hey["email"], hey["password"]], one=True)
        try:
            session["current_user_id"]=last_user["id"]
            for x in ['username','country_id','phone','email','password']:
                session[x]=hey[x]
        except:
            return render_template("userlogin.html")
    return render_template("userlogin.html")
@app.route("/add_one_choreography", methods=["GET","POST"])
def add_one_choreography():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        one_user = query_db("insert into choreography (name,user_id,description) values (:name,:user_id,:description)",hey)
        user = query_db('select * from choreography')

        return render_template("choreographyform.html", choreographys=user, one_user=one_user, the_title="add new choreography", touslesuser=touslesuser)


    touslesuser= query_db("select * from user")

    user = query_db('select * from choreography')
    one_user = query_db("select * from choreography limit 1", one=True)
    return render_template("choreographyform.html", choreographys=user, one_user=one_user, the_title="add new choreography", touslesuser=touslesuser)

@app.route("/add_one_circus_choreography", methods=["GET","POST"])
def add_one_circus_choreography():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        tousleschoreography= query_db("select * from choreography")

        one_user = query_db("insert into circus_choreography (choreography_id) values (:choreography_id)",hey)
        user = query_db('select * from circus_choreography')

        return render_template("circus_choreographyform.html", circus_choreographys=user, one_user=one_user, the_title="add new circus_choreography", tousleschoreography=tousleschoreography)


    tousleschoreography= query_db("select * from choreography")

    user = query_db('select * from circus_choreography')
    one_user = query_db("select * from circus_choreography limit 1", one=True)
    return render_template("circus_choreographyform.html", circus_choreographys=user, one_user=one_user, the_title="add new circus_choreography", tousleschoreography=tousleschoreography)

@app.route("/add_one_step_circus_choreograph", methods=["GET","POST"])
def add_one_step_circus_choreograph():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslescircus_choreography= query_db("select * from circus_choreography")

        one_user = query_db("insert into step_circus_choreograph (name,description,circus_choreography_id) values (:name,:description,:circus_choreography_id)",hey)
        user = query_db('select * from step_circus_choreograph')

        return render_template("step_circus_choreographform.html", step_circus_choreographs=user, one_user=one_user, the_title="add new step_circus_choreograph", touslescircus_choreography=touslescircus_choreography)


    touslescircus_choreography= query_db("select * from circus_choreography")

    user = query_db('select * from step_circus_choreograph')
    one_user = query_db("select * from step_circus_choreograph limit 1", one=True)
    return render_template("step_circus_choreographform.html", step_circus_choreographs=user, one_user=one_user, the_title="add new step_circus_choreograph", touslescircus_choreography=touslescircus_choreography)

@app.route("/add_one_dance_choreography", methods=["GET","POST"])
def add_one_dance_choreography():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        tousleschoreography= query_db("select * from choreography")

        one_user = query_db("insert into dance_choreography (choreography_id) values (:choreography_id)",hey)
        user = query_db('select * from dance_choreography')

        return render_template("dance_choreographyform.html", dance_choreographys=user, one_user=one_user, the_title="add new dance_choreography", tousleschoreography=tousleschoreography)


    tousleschoreography= query_db("select * from choreography")

    user = query_db('select * from dance_choreography')
    one_user = query_db("select * from dance_choreography limit 1", one=True)
    return render_template("dance_choreographyform.html", dance_choreographys=user, one_user=one_user, the_title="add new dance_choreography", tousleschoreography=tousleschoreography)

@app.route("/add_one_step_dance_choreography", methods=["GET","POST"])
def add_one_step_dance_choreography():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesdance_choreography= query_db("select * from dance_choreography")

        one_user = query_db("insert into step_dance_choreography (name,description,dance_choreography_id) values (:name,:description,:dance_choreography_id)",hey)
        user = query_db('select * from step_dance_choreography')

        return render_template("step_dance_choreographyform.html", step_dance_choreographys=user, one_user=one_user, the_title="add new step_dance_choreography", touslesdance_choreography=touslesdance_choreography)


    touslesdance_choreography= query_db("select * from dance_choreography")

    user = query_db('select * from step_dance_choreography')
    one_user = query_db("select * from step_dance_choreography limit 1", one=True)
    return render_template("step_dance_choreographyform.html", step_dance_choreographys=user, one_user=one_user, the_title="add new step_dance_choreography", touslesdance_choreography=touslesdance_choreography)

@app.route("/add_one_begin_sentence", methods=["GET","POST"])
def add_one_begin_sentence():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesuser= query_db("select * from user")

        one_user = query_db("insert into begin_sentence (user_id,content) values (:user_id,:content)",hey)
        user = query_db('select * from begin_sentence')

        return render_template("begin_sentenceform.html", begin_sentences=user, one_user=one_user, the_title="add new begin_sentence", touslesuser=touslesuser)


    touslesuser= query_db("select * from user")

    user = query_db('select * from begin_sentence')
    one_user = query_db("select * from begin_sentence limit 1", one=True)
    return render_template("begin_sentenceform.html", begin_sentences=user, one_user=one_user, the_title="add new begin_sentence", touslesuser=touslesuser)

@app.route("/add_one_nextword", methods=["GET","POST"])
def add_one_nextword():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesbegin_sentence= query_db("select * from begin_sentence")

        one_user = query_db("insert into nextword (begin_sentence_id,content,probability,temperature,description) values (:begin_sentence_id,:content,:probability,:temperature,:description)",hey)
        user = query_db('select * from nextword')

        return render_template("nextwordform.html", nextwords=user, one_user=one_user, the_title="add new nextword", touslesbegin_sentence=touslesbegin_sentence)


    touslesbegin_sentence= query_db("select * from begin_sentence")

    user = query_db('select * from nextword')
    one_user = query_db("select * from nextword limit 1", one=True)
    return render_template("nextwordform.html", nextwords=user, one_user=one_user, the_title="add new nextword", touslesbegin_sentence=touslesbegin_sentence)

@app.route("/add_one_choosenextword", methods=["GET","POST"])
def add_one_choosenextword():

    if request.method == 'POST':

        the_username = "anonyme"
        hey=dict(request.form)


        touslesnextword= query_db("select * from nextword")

        one_user = query_db("insert into choosenextword (nextword_id,content,probability,temperature,description) values (:nextword_id,:content,:probability,:temperature,:description)",hey)
        user = query_db('select * from choosenextword')

        return render_template("choosenextwordform.html", choosenextwords=user, one_user=one_user, the_title="add new choosenextword", touslesnextword=touslesnextword)


    touslesnextword= query_db("select * from nextword")

    user = query_db('select * from choosenextword')
    one_user = query_db("select * from choosenextword limit 1", one=True)
    return render_template("choosenextwordform.html", choosenextwords=user, one_user=one_user, the_title="add new choosenextword", touslesnextword=touslesnextword)

