from flask import Flask,jsonify,request
app=Flask(__name__)
students=[{'id':1,'name':'kkv','age':24},
           {'id':2,'name':'ganesh','age':20},
           {'id':3,'name':'sankar','age':25},
            {'id':4,'name':'ajay','age':21},
            {'id':5,'name':'vijay','age':18}]
@app.route('/')
def home():
    return jsonify({'message':'Welcome to Student API!'})

@app.route('/students',methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students',methods=['POST'])
def add_student():
    new_student=request.get_json()
    students.append(new_student)
    return jsonify({'message':'Student added!','data':new_student}),201

@app.route('/students/<int:id>',methods=['GET'])
def get_student(id):
    
    for student in students:
        if student['id']==id:
            return jsonify(student)
    return jsonify({'message':'Student not found!'}),404

@app.route('/students/<int:id>',methods=['PUT'])
def update_student(id):
    for student in students:
        if student['id']==id:
            data=request.get_json()
            student.update(data)
            return jsonify({'message':'Student updated!','data':student})
    return jsonify({'message':'Student not found!'}),404

@app.route('/students/<int:id>',methods=['DELETE'])
def delete_student(id):
    for student in students:
        if student['id']==id:
            students.remove(student)
            return jsonify({'message':'Student deleted!'})
    return jsonify({'message':'Student not found!'}),404
if __name__=='__main__':
    app.run(debug=True)
    

            

            
            
       
           