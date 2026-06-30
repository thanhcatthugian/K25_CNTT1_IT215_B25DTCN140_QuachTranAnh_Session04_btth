from fastapi import FastAPI,Query,Path,HTTPException,status

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get("/course")

def show_all():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/course/search")
def search_courses(mode:str=Query(None),category:str = Query(None)):
    if not mode and category:
        return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }
    elif category:
        cater_list = []
        for i in courses:
            if i["category"].lower()==category.lower():
                cater_list.append(i)
        if cater_list:
            return{
                "message": "Lấy danh sách khóa học thành công",
                "data": cater_list
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Khong tim thay du lieu"
            )
    elif mode:
        mode_list = []
        for i in courses:
            if i["mode"].lower()==mode.lower():
                mode_list.append(i)
        if mode_list:
            return{
                "message": "Lấy danh sách khóa học thành công",
                "data": mode_list
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Khong tim thay du lieu"
            )
    elif category and mode:
        cater_mode_list = []
        for i in courses:
            if i["mode"].lower()==mode.lower() and i["category"].lower() == category.lower():
                cater_mode_list.append(i)
        if cater_mode_list:
            return{
                "message": "Lấy danh sách khóa học thành công",
                "data": cater_mode_list
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Khong tim thay du lieu"
            )
@app.get("/course/{course_id}")

def get_course_id(course_id:int = Path(...)):
    for i in courses:
        if i["id"] == course_id:
            return{
                "message": "Tìm thấy khóa học",
                "data":courses[courses.index(i)]
            }
    else:
        return{
            "message": "Không tìm thấy khóa học"
        }