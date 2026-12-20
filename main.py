from fastapi import FastAPI,HTTPException,Path,Query
from pydantic import BaseModel,Field,EmailStr
import json

app = FastAPI()
#helper function 
@app.get("/student")
def load_data():
    with open("student.json","r") as fs:
        return json.load(fs)

def save_student(data):
    with open("student.json","w") as fs:
        return json.dump(data , fs , indent= 4 )


#read the data by id
@app.get("/stud/{student_id}")
def student_data(student_id:str):
    data = load_data()

    if student_id not in data:
        raise HTTPException(
            status_code=404,
            details = f"Student_id not found {student_id}"
        )
    return data[student_id]

#give the course of the data
@app.get("/filter")
def filter_data(course:str = Query(None,
                            description = "show only student in course",
                                examples = ["MCA"])):
    data = load_data()

    if course is None:
        return data

    filter = {}
    for student_id, info in data.items():
        if info["course"] == course:
            filter[student_id] = info

    return filter
        
#Sort the student
student_field = ["marks","age","id"]
order_field = ["asc","desc"]
@app.get("/sort")
def sort_student(
        sort_by : str = Query(None , description="Sort by marks , age , id ",examples = ["marks"]),
        order   : str = Query('asc' , description="Order by asc and desc",examples = ['asc','desc'])
    ):

    #Sort_by {marks,age , id}
    if sort_by not in student_field:
        raise HTTPException(
            status_code=404,
            details = f"sort_by is not like this {student_field} yours is {sort_by}"
        )

    #order is {asc,desc}
    if order not in order_field:
        raise HTTPException(
            status_code=404,
            details = f"order is not like this {order_field} your is {order}"
        )

    
    data = load_data()

    student = []
    for student_id,info in data.items():
        info["id"] = student_id
        student.append(info)


    #Sort the specific field of lis

    reverse = (order == 'desc')
    sorted_students = sorted(student ,
             key = lambda s:s[sort_by],
             reverse=reverse)
    
    return sorted_students

#pagination the  data student
@app.get("/paginate")
def paginate_student(page:int=Query(1,ge = 1,description = "Which page you want "), 
                    limit:int=Query(2,ge = 2,le = 70,description="which last page you want")):
    data = load_data()

    #turn tha dic into list 
    student = []
    for student_id , info in data.items():
        info["id"] = student_id
        student.append(info)

    start = (page-1)*limit
    end = page*limit

    student_data = student[start:end]
    total_student = len(student_data)

    return{
        "page" : page,
        "limit": limit,
        "total_student":total_student,
        "student":student_data
    }

class Student(BaseModel):
    id   :  str = Field(...)
    name :  str = Field(...,min_length=2,max_length=40)
    age  :  int = Field(...,gt = 5 , lt = 90)
    email:  EmailStr
    course : str
    semester : int
    marks :  int
    city   :   str

@app.post("/create" , status_code=201)
def create_student(student : Student):

    data = load_data()

    if student.id in data:
        raise HTTPException(
            status_code=409,
            detail="Student ID already exists"
    )

    data[student.id] = student.model_dump(exclude={"id"})

    save_student(data)

    return {
        "message": "Student created",
        "Student":student
    }

class UpdateStudent(BaseModel):
    name: str = Field(..., min_length=2, max_length=40)
    age: int = Field(..., gt=5, lt=90)
    email: EmailStr
    course: str
    semester: int
    marks: int
    city: str


@app.put("/updata/{student_id}")
def updata_Student(
    student: UpdateStudent,
    student_id: str = Path(...)
):
    data = load_data()

    # Check ID
    if student_id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"Student id not found {student_id}"
        )

    # Get existing student data
    exiting = data[student_id]

    # Convert Pydantic model into dictionary
    updata = student.model_dump(exclude_unset=True)

    # Update existing data
    for key, value in updata.items():
        exiting[key] = value

    # Validate updated data
    updated_student = Student(**exiting)

    # Save updated data
    data[student_id] = updated_student.model_dump()

    save_student(data)

    return {
        "message": "Student updated successfully",
        "Student": updated_student
    }

@app.delete("/delete/{student_id}")
def delete_student(
     student_id: str = Path(...)
):
    data = load_data()

    if  student_id  not in data :
        raise HTTPException(
            status_code=404,
            detail=f"student not in {student_id}"
        )

    del data[student_id]

    save_student(data)

    return{
        "message" : "Student delete succesfully",
    }

