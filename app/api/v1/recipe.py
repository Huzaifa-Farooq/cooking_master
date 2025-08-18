from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.recipe import RecipeDetail
from app.crud import recipe as crud
from app.db.session import get_db

from fastapi import HTTPException


router = APIRouter()

@router.get("/", response_model=List[RecipeDetail])
def list_recipes(skip: int = 0, limit: int = 1, db: Session = Depends(get_db)):
    return crud.get_recipes(db, skip=skip, limit=limit)


@router.get("/{recipe_id}", response_model=RecipeDetail)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = crud.get_recipe_by_id(db, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    
    return recipe


# @router.get("/by-country/{country}", response_model=List[RecipeDetail])
# def get_by_country(country: str, db: Session = Depends(get_db)):
#     return crud.get_recipes_by_country(db, country)


# @router.post("/", response_model=Recipe)
# def create_new_recipe(recipe: RecipeCreate, db: Session = Depends(get_db)):
#     return crud.create_recipe(db, recipe)
