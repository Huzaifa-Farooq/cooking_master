from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.recipe import Recipe
from app.schemas.recipe import RecipeDetail


# def create_recipe(db: Session, recipe: RecipeCreate) -> Recipe:
#     db_recipe = Recipe(**recipe.dict())
#     db.add(db_recipe)
#     db.commit()
#     db.refresh(db_recipe)
#     return db_recipe


def get_recipe_by_id(db: Session, recipe_id: int) -> Optional[RecipeDetail]:
    return db.query(Recipe).filter(Recipe.id == recipe_id).first()


def get_recipes(db: Session, skip: int = 0, limit: int = 10) -> List[RecipeDetail]:
    return db.query(Recipe).offset(skip).limit(limit).all()


def get_by_country(db: Session, country: str, skip: int = 0, limit: int = 10) -> Optional[List[RecipeDetail]]:
    return db.query(Recipe).filter(Recipe.country == country).offset(skip).limit(limit).all()

