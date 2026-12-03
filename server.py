from flask import Flask 

app = Flask(__name__) #อ้างไปที่ Flask class เพื่อสร้างแอปพลิเคชัน Flask ใหม่

@app.route('/') #กำหนดเส้นทาง URL สำหรับฟังก์ชันนี้
def index(): #ฟังก์ชันที่ทำงานเมื่อเข้าถึงเส้น
    return '''
    <!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Bootstrap demo</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX" crossorigin="anonymous">

  </head>
  <body>
    <div class="container"> 

    <h1>Hello, world!</h1>
    <a class='btn btn-outline-success' href= '/about'>About me</a>
    
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js" integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu" crossorigin="anonymous"></script>
  </body>
</html>
'''

@app.route('/about') #กำหนดเส้นทาง URL สำหรับฟังก์ชันนี้
def about(): #ฟังก์ชันที่ทำงานเมื่อเข้าถึงเส้นทาง /about
    return "<h2>my name snachai !</h2>" #ส่งข้อความกลับไปยังผู้ใช้
@app.route('/contact') #กำหนดเส้นทาง URL สำหรับฟังก์ชันนี้
def contact(): #ฟังก์ชันที่ทำงานเมื่อเข้าถึงเส้นทาง /contact
    return "<p>my email is snachairobroo@gmail.com </p> <br> <p>phone number is 099-999-9999</p>" #ส่งข้อความกลับไปยังผู้ใช้