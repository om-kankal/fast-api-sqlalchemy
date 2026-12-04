from fastapi import FastAPI, status , HTTPException
from pydantic import BaseModel
import model
from database import sessionLocal

app = FastAPI()
db = sessionLocal()

class Person(BaseModel):
    id:int
    firstname : str
    lastname : str
    isMale : bool

class Our_Base_Model(BaseModel):
    class Config:
        orm_mode = True

@app.get("/",response_model=list[Person], status_code=status.HTTP_200_OK)
def getallpersons():
    getall = db.query(model.Person).all()
    return getall

@app.get("/add/{person_id}", response_model=Person, status_code=status.HTTP_200_OK)
def getone(person_id:int):
    getsingle = db.query(model.Person).filter(model.Person.id == person_id).first()

    if getsingle is not None:
        return getsingle
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="person id not found")



@app.post("/add", response_model=Person, status_code=status.HTTP_201_CREATED)
def add(person:Person):
    newPerson = model.Person(
        id = person.id,
        firstname = person.firstname,
        lastname = person.lastname,
        isMale = person.isMale
    )
    first_person = db.query(model.Person).filter(model.Person.id == person.id).first()

    if first_person is not None:
        raise HTTPException(status_code = status.HTTP_406_NOT_ACCEPTABLE)

    db.add(newPerson)
    db.commit()
    return newPerson
    

@app.put('/update/{person_id}', response_model=Person, status_code=status.HTTP_200_OK)
def updation(person_id:int, person:Person):
    find_person = db.query(model.Person).filter(model.Person.id == person_id).first()

    if find_person is not None:
        find_person.id = person.id
        find_person.firstname = person.firstname
        find_person.lastname = person.lastname
        find_person.isMale = person.isMale

        db.commit()
        return find_person
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Person not found....")

@app.delete('/delete/{person_id}', response_model=Person, status_code=status.HTTP_200_OK)
def deletion(person_id:int):
    finding = db.query(model.Person).filter(model.Person.id == person_id).first()

    if finding is not None:
        db.delete(finding)
        db.commit()
        return finding
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="person not found or already deleted...")