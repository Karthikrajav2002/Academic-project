from flask import Flask, render_template, request, session, flash ,send_file
import mysql.connector
#new
from datetime import datetime
#new
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import string
import docx  # for reading .docx files
import fitz  # PyMuPDF, for reading .pdf files

# Ensure necessary NLTK packages are downloaded
nltk.download('punkt')
nltk.download('stopwords')

app = Flask(__name__)
app.config['SECRET_KEY'] = 'aaa'


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/AdminLogin')
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route('/NewStudent')
def NewStudent():
    return render_template('NewStudent.html')


@app.route('/StudentLogin')
def StudentLogin():
    return render_template('StudentLogin.html')


@app.route('/NewScholarship')
def NewScholarship():
    return render_template('NewScholarship.html')


@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    error = None
    if request.method == 'POST':
        if request.form['uname'] == 'admin' and request.form['password'] == 'admin':
            conn = mysql.connector.connect(user='root', password='', host='localhost',
                                           database='1collegesscholarshipnewdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM studenttb")
            data = cur.fetchall()
            flash('Your are logged in....!')
            return render_template('AdminHome.html', data=data)

        else:
            flash('UserName or Password is wrong....!')
            return render_template('index.html')


@app.route("/AdminHome")
def AdminHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM studenttb")
    data = cur.fetchall()
    return render_template('AdminHome.html', data=data)


@app.route("/newsch", methods=['GET', 'POST'])
def newsch():
    if request.method == 'POST':
        regno = request.form['sname']
        uname = request.form['Scholarship']
        gender = request.form['Announced']
        mobile = request.form['year']
        email = request.form['amt']
        address = request.form['payment']
        depart = request.form['cer1']
        Batch = request.form['cer2']
        year = request.form['info']
        import random
        file = request.files['file']
        fnew = random.randint(1111, 9999)
        savename = str(fnew) + ".png"
        file.save("static/upload/" + savename)

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        cursor.execute(
            "insert into schloartb values('','" + regno + "','" + uname + "','" + gender + "','" + mobile + "','" + email + "','" + address + "' ,'" + depart + "','" + Batch + "','" + year + "','" + savename + "')")
        conn.commit()
        conn.close()

        flash("Record Saved!")
        return render_template('NewScholarship.html')


@app.route("/Remove")
def Remove():
    id = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute(
        "delete from schloartb where id='" + id + "'")
    conn.commit()
    conn.close()
    flash('scholarship  info Remove Successfully!')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM schloartb  ")
    data = cur.fetchall()
    return render_template('ScholarshipInfo.html', data=data)


@app.route("/ScholarshipInfo")
def ScholarshipInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM schloartb  ")
    data = cur.fetchall()
    return render_template('ScholarshipInfo.html', data=data)


@app.route("/newstudent", methods=['GET', 'POST'])
def newstudent():
    if request.method == 'POST':
        regno = request.form['regno']
        uname = request.form['uname']
        gender = request.form['gender']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['Address']
        depart = request.form['depart']
        Batch = request.form['Batch']
        year = request.form['year']
        Shift = request.form['Shift']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        cursor.execute(
            "insert into studenttb values('','" + regno + "','" + uname + "','" + gender + "','" + mobile + "','" + email + "','" + address + "' ,'" + depart + "','" + Batch + "','" + year + "','" + Shift + "')")
        conn.commit()
        conn.close()

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM studenttb  ")
        data = cur.fetchall()

        flash("Record Saved!")
        return render_template('NewStudent.html', data=data)


@app.route("/studentlogin", methods=['GET', 'POST'])
def studentlogin():
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from studenttb where RegisterNo='" + username + "' and name='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            flash('Username or Password is wrong')
            return render_template('index.html')
        else:
            session['mob'] = data[4]
            conn = mysql.connector.connect(user='root', password='', host='localhost',
                                           database='1collegesscholarshipnewdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM studenttb where RegisterNo='" + username + "' and Name='" + password + "'")
            data = cur.fetchall()

            flash("you are successfully logged in")
            return render_template('StudentHome.html', data=data)


@app.route('/StudentHome')
def StudentHome():

    regno = session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM studenttb where RegisterNo='" + regno + "' ")
    data = cur.fetchall()
    return render_template('StudentHome.html', data=data)


@app.route("/Search")
def Search():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM schloartb  ")
    data = cur.fetchall()
    return render_template('Search.html', data=data)


@app.route("/search", methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        Scholarship = request.form['Scholarship']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cur = conn.cursor()
        cur.execute("SELECT * FROM schloartb  where ScholarshipType='" + Scholarship + "'")
        data = cur.fetchall()
        return render_template('Search.html', data=data)


@app.route("/Apply")
def Apply():
    id = request.args.get('id')
    session['id'] = id

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute("SELECT  *  FROM schloartb  where  id='" + id + "'")
    data = cursor.fetchone()

    if data:
        sname = data[1]
        pay = data[6]


    else:
        return 'No Record Found!'

    return render_template('Apply.html', sname=sname, pay=pay)


@app.route("/apply", methods=['GET', 'POST'])
def apply():
    if request.method == 'POST':
        #new
        sname = request.form['sname']
        """payment = request.form['payment']
        mark = request.form['Mark']
        pmark = (float(mark) / 100) * float(payment)"""
        payment = request.form['payment']
        mark = request.form['Mark']

        payment_amount = float(payment)
        try:
            percentage = round(int(mark) / 6, 2)
        except (ValueError, ZeroDivisionError):
            percentage = 0  # or show an error message
        pmark = round((payment_amount * percentage) / 100, 2)
        #new


        file1 = request.files['file1']
        file1.save("static/upload/" + file1.filename)
        file2 = request.files['file2']
        file2.save("static/upload/" + file2.filename)

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        #cursor.execute(
            #"insert into applytb values('','" + session['uname'] + "','" + session['mob'] + "','" + sname + "','" + file1.filename + "','" + file2.filename + "','"+ payment +"','"+ percentage +"','"+ str(pmark) +"','waiting')")
        cursor.execute(
            "insert into applytb values('','" + session['uname'] + "','" + session[
                'mob'] + "','" + sname + "','" + file1.filename + "','" + file2.filename + "','" + payment + "','" + percentage + "','" + str(
                pmark) + "','waiting')")
        conn.commit()
        conn.close()

        flash("Record Saved!")
        return render_template('Apply.html')


@app.route("/Status")
def Status():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM applytb where UserName='" + session['uname'] + "'   ")
    data = cur.fetchall()
    return render_template('Status.html', data=data)


@app.route("/ApplyInfo")
def ApplyInfo():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM applytb where status='waiting'   ")
    data = cur.fetchall()
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM applytb")
    data1 = cur.fetchall()
    return render_template('ApplyInfo.html', data=data,data1=data1)


@app.route("/Accept")
def Accept():
    id = request.args.get('id')
    mob = request.args.get('mob')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute(
        "update  applytb set status='Approved' where id='" + id + "'")
    conn.commit()
    conn.close()
    flash('scholarship  info Approved Successfully !')
    sendmsg(mob, 'scholarship  info Approved Successfully!')

    return ApplyInfo()


@app.route("/Reject")
def Reject():
    id = request.args.get('id')
    mob = request.args.get('mob')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute(
        "update  applytb set status='Reject' where id='" + id + "'")
    conn.commit()
    conn.close()
    flash('scholarship  info Reject !')
    sendmsg(mob,'scholarship  info Reject')

    return ApplyInfo()


@app.route("/down1")
def down1():
    id = request.args.get('id')
    print(id)
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute("SELECT * from applytb where id ='" + id + "'   ")
    data = cursor.fetchone()
    if data is None:

        return 'Assingment Not Upload'
    else:
        print(data[4])
        filename = data[4]

        return send_file('static/upload/' + filename, as_attachment=True)

@app.route("/down2")
def down2():
    id = request.args.get('id')
    print(id)

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute("SELECT * from applytb where id ='" + id + "'   ")
    data = cursor.fetchone()
    if data is None:

        return 'Assingment Not Upload'
    else:
        print(data[5])
        filename = data[5]

        return send_file('static/upload/' + filename, as_attachment=True)


#====================Officer===================


@app.route("/NewOfficer")
def NewOfficer():
    return render_template('NewOfficer.html')



@app.route("/newofficer", methods=['GET', 'POST'])
def newofficer():
    if request.method == 'POST':
        name = request.form['name']
        mobile = request.form['mobile']
        email = request.form['email']
        address = request.form['address']
        username = request.form['uname']
        password = request.form['password']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        cursor.execute(
            "insert into officertb values('','" + name + "','" + mobile + "','" + email + "','" + address + "','" + username + "','" + password + "')")
        conn.commit()
        conn.close()
        flash("Record Saved!")

    return render_template('OfficerLogin.html')


@app.route('/AOfficer')
def AOfficer():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM officertb")
    data = cur.fetchall()
    return render_template('AOfficer.html', data=data)


@app.route("/AORemove")
def AORemove():
    id = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cursor = conn.cursor()
    cursor.execute(
        "delete from officertb where id='" + id + "'")
    conn.commit()
    conn.close()
    flash('Officer info Removed Successfully!')
    return AOfficer()


@app.route('/OfficerLogin')
def OfficerLogin():
    return render_template('OfficerLogin.html')



@app.route("/officerlogin", methods=['GET', 'POST'])
def officerlogin():
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['sname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from officertb where username='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            flash('Username or Password is wrong')
            return render_template('OfficerLogin.html', data=data)

        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM officertb where username='" + username + "' and password='" + password + "'")
            data = cur.fetchall()
            flash("you are successfully logged in")
            return render_template('OfficerHome.html', data=data)


@app.route('/OfficerHome')
def OfficerHome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM officertb  where username='" + session['sname'] + "' ")
    data = cur.fetchall()
    return render_template('OfficerHome.html', data=data)

#==================UserSearch==============

from docx import Document
from fpdf import FPDF

# Function to read text from .docx files
def read_docx(file_path):
    doc = docx.Document(file_path)
    text = '\n'.join([paragraph.text for paragraph in doc.paragraphs])
    return text


# Function to read text from .pdf files
def read_pdf(file_path):
    text = ""
    with fitz.open(file_path) as pdf:
        for page_num in range(pdf.page_count):
            page = pdf[page_num]
            text += page.get_text()
    return text


# Function to compute term frequency
def compute_term_frequency(text):
    # Tokenize the text into words
    words = word_tokenize(text)

    # Convert words to lowercase and remove punctuation and stopwords
    stop_words = set(stopwords.words('english'))
    words = [word.lower() for word in words if word.isalpha() and word.lower() not in stop_words]

    #print(words)

    # Calculate term frequency (TF)
    term_frequency = Counter(words)
    #top_terms = term_frequency.most_common(5)

    return term_frequency

def process_file(file_path, fname):
    # Determine file type and read accordingly
    if file_path.endswith('.docx'):
        text = read_docx(file_path)


    elif file_path.endswith('.pdf'):
        text = read_pdf(file_path)
        output_pdf = "./static/dupload/" + fname


    else:
        raise ValueError("Unsupported file format. Only .docx ,.txt and .pdf are supported.")
        # flash("Unsupported file format. Only .docx ,.txt and .pdf are supported.")
        # return render_template('UserFileUpload.html', uname=session['uname'])

    # Compute term frequency
    tf = compute_term_frequency(text)
    return tf


@app.route('/USearch')
def USearch():
    return render_template('USearch.html')


@app.route("/searchschol", methods=['GET', 'POST'])
def searchschol():
    if request.method == 'POST':

        import random
        import os
        fnew = random.randint(1111, 9999)
        file = request.files['file']
        savename = str(fnew) + file.filename
        file.save("static/upload/" + savename)

        filepath = "./static/upload/" + savename
        head, tail = os.path.split(filepath)

        tf = process_file(filepath, savename)
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cursor = conn.cursor()
        cursor.execute(
            "truncate  table  temptb")
        conn.commit()
        conn.close()
        for word in tf:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * from schloartb where ScholarshipName like'%" + word + "%'  ")
            data = cursor.fetchone()
            if data:
                conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO temptb VALUES ('','" + str(data[0]) + "','" + data[1] + "','" + data[2] + "','" + data[3] + "','" +
                    data[4] + "','" + data[5] + "','"+ data[6] +"','"+ data[7] +"','"+ data[8] +"','"+ data[9] +"','"+ data[10] +"')")
                conn.commit()
                conn.close()
        flash('Resume Upload successfully')
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1collegesscholarshipnewdb')
        cur = conn.cursor()
        cur.execute("SELECT distinct cid,ScholarshipName,ScholarshipType,Announced,Year,Amount,Payment,Certificate1,Certificate2,OtherInfo,Image FROM temptb  ")
        data = cur.fetchall()
        return render_template('UResult.html', data=data)


def sendmsg(targetno,message):
    import requests
    requests.post(
        "http://sms.creativepoint.in/api/push.json?apikey=6555c521622c1&route=transsms&sender=FSSMSS&mobileno=" + targetno + "&text=Dear customer your msg is " + message + "  Sent By FSMSG FSSMSS")

## ================== Payment Module ==================

@app.route("/Payment")
def Payment():
    app_id = request.args.get('id')
    mob = request.args.get('mob')

    if not app_id:
        flash("Invalid application.")
        return ApplyInfo()

    conn = mysql.connector.connect(user='root', password='', host='localhost',
                                   database='1collegesscholarshipnewdb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM applytb WHERE id='" + app_id + "'")
    app_data = cur.fetchone()
    conn.close()

    if not app_data:
        flash("Application not found.")
        return ApplyInfo()

    # applytb: (id, UserName, Mobile, schloarship, Certificate1, Certificate2,
    #           SAmount, Percentage, SanctionAmount, Status)
    apply_id = app_data[0]
    username = app_data[1]
    mobile = app_data[2]
    scholarship_name = app_data[3]
    sanction_amount = app_data[8]

    return render_template(
        "payment.html",
        apply_id=apply_id,
        username=username,
        mobile=mobile,
        scholarship_name=scholarship_name,
        sanction_amount=sanction_amount
    )


@app.route("/SavePayment", methods=['POST'])
def SavePayment():
    apply_id = request.form.get('ApplyId')
    username = request.form.get('UserName')
    mobile = request.form.get('Mobile')
    scholarship_name = request.form.get('ScholarshipName')
    sanction_amount = request.form.get('SanctionAmount')
    payment_method = request.form.get('PaymentMethod')
    transaction_id = request.form.get('TransactionId')
    payment_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "Paid"

    conn = mysql.connector.connect(user='root', password='', host='localhost',
                                   database='1collegesscholarshipnewdb')
    cursor = conn.cursor()

    # Insert payment record
    cursor.execute(
        "INSERT INTO paymenttb "
        "(ApplyId, UserName, Mobile, ScholarshipName, SanctionAmount, "
        "PaymentMethod, TransactionId, PaymentDate, Status) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)",
        (apply_id, username, mobile, scholarship_name, sanction_amount,
         payment_method, transaction_id, payment_date, status)
    )

    # Mark application as Approved (you already treat Approved as final)
    cursor.execute(
        "UPDATE applytb SET Status='Approved' WHERE id=%s",
        (apply_id,)
    )

    conn.commit()
    conn.close()

    flash("Payment completed successfully!")
    # Optional SMS
    # sendmsg(mobile, 'Scholarship payment completed successfully!')

    return ApplyInfo()
#new


if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)
