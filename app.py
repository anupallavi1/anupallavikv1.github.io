from flask import Flask,request,jsonify
import mysql.connector
from flask_cors import CORS
app=Flask(_name_)
CORS(app)
DB_CONFIG={
    "host":"localhost",
    "user":"root",
    "password":"root",
    "database":"login_app"
}
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)
def init_db():
    db=mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    cursor=db.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS login_app")
    cursor.close()
    db..close()
    db=get_db_connection()
    cursor=db.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users_auth(id INT AUTO_INCREMENT PRIMARY KEY,username VARCHAR(255)UNIQUE NOT NULL,password VARCHAR(255) NOT NULL)""")
    db.commit(
    cursor.close()
    db.close()
    init_db()
    if __name__ =='__main__':
        app.run(debug=true,port=5001
                   )
@app.route('/api/signup',method=['POST'])

















def signup();




    username= data['username']


    db=get_db_connection()
    cursor=db.cursor()
    try:
        sql="INSERT INTO user_auth (username,password) VALUES (%s,%s)"
        val=(username,password)
        cursor.execute(sql,val)
        db.commit()
        return jsonify{"message":"User registered successfully"}),201





        cursor.close()


@app.route('/api/login',methods=['POST'])
def login():
    data=request.get_json()
    if not data or not data.get('username') or not data.get('password')
        return jsonify({"error":"Please provide both username and password"}),400

    username=data['username']
    password=['password']

    db=get_db_connection()
    cursor=db.cursor(dictionary=True)
    try:
        sql="SELECT*FROM users_auth WHERE username=%s AND password=%s"
        val=(username,password)
        cursor.execute(sql,val)
        user=cursor.fetchone()

        if user:
            return"200 OK" ,200
        else:
            return jsonify({"error":"Invalid credentials"}),401
    except
        