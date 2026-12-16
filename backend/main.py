import os
from datetime import date
from typing import Literal

import django

# Initialisation de Django pour permettre à FastAPI
# d'utiliser les modèles et les paramètres du projet.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "university.settings")
django.setup()

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, ConfigDict

from students.models import Student


app = FastAPI(
    title="University API",
    description="API de gestion des étudiants de l'université",
    version="1.0.0",
)


# Schéma utilisé pour créer un étudiant.
class StudentCreate(BaseModel):
    name: str
    date_of_birth: date | None = None
    sexe: Literal["F", "M"]


# Schéma utilisé pour remplacer toutes les informations.
class StudentReplace(BaseModel):
    name: str
    date_of_birth: date | None
    sexe: Literal["F", "M"]


# Schéma utilisé pour modifier seulement certains champs.
class StudentPatch(BaseModel):
    name: str | None = None
    date_of_birth: date | None = None
    sexe: Literal["F", "M"] | None = None


# Schéma des données retournées par l'API.
class StudentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    date_of_birth: date | None
    sexe: str


def get_student_or_404(student_id: int) -> Student:
    try:
        return Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Etudiant introuvable",
        )


@app.get("/")
def home():
    return {"message": "Bienvenue sur University API"}


@app.get("/students", response_model=list[StudentOut])
def list_students():
    return Student.objects.all().order_by("id")


@app.post(
    "/students",
    response_model=StudentOut,
    status_code=status.HTTP_201_CREATED,
)
def create_student(student_data: StudentCreate):
    student = Student.objects.create(**student_data.model_dump())
    return student


@app.get(
    "/students/{student_id}",
    response_model=StudentOut,
    responses={404: {"description": "Etudiant introuvable"}},
)
def get_student(student_id: int):
    return get_student_or_404(student_id)


@app.put(
    "/students/{student_id}",
    response_model=StudentOut,
    responses={404: {"description": "Etudiant introuvable"}},
)
def replace_student(student_id: int, student_data: StudentReplace):
    student = get_student_or_404(student_id)

    for field, value in student_data.model_dump().items():
        setattr(student, field, value)

    student.save()
    return student


@app.patch(
    "/students/{student_id}",
    response_model=StudentOut,
    responses={
        400: {"description": "Aucune modification fournie"},
        404: {"description": "Etudiant introuvable"},
    },
)
def update_student(student_id: int, student_data: StudentPatch):
    student = get_student_or_404(student_id)
    changes = student_data.model_dump(exclude_unset=True)

    if not changes:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Aucune modification fournie",
        )

    if "name" in changes and changes["name"] is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Le nom ne peut pas être null",
        )

    if "sexe" in changes and changes["sexe"] is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Le sexe ne peut pas être null",
        )

    for field, value in changes.items():
        setattr(student, field, value)

    student.save()
    return student


@app.delete(
    "/students/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Etudiant introuvable"}},
)
def delete_student(student_id: int):
    student = get_student_or_404(student_id)
    student.delete()
    return Response(status_code=status.HTTP_204_NO_CONTENT)