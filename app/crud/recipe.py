from sqlalchemy.orm import Session
from typing import List, Optional, Tuple
from app.models.recipe import Recipe
from app.schemas.recipe import RecipeDetail, RecipeFilters


# def create_recipe(db: Session, recipe: RecipeCreate) -> Recipe:
#     db_recipe = Recipe(**recipe.dict())
#     db.add(db_recipe)
#     db.commit()
#     db.refresh(db_recipe)
#     return db_recipe


def get_recipe_by_id(db: Session, recipe_id: int) -> Optional[RecipeDetail]:
    return db.query(Recipe).filter(Recipe.id == recipe_id).first()


def get_recipes(db: Session, skip: int = 0, limit: int = 10) -> Tuple[List[RecipeDetail], int]:
    query = db.query(Recipe)
    total = query.count()
    recipes = query.offset(skip).limit(limit).all()
    return recipes, total


def get_by_country(db: Session, country: str, skip: int = 0, limit: int = 10) -> Optional[List[RecipeDetail]]:
    return db.query(Recipe).filter(Recipe.country == country).offset(skip).limit(limit).all()


def get_regions(db: Session) -> Optional[List[str]]:
    result = db.query(Recipe.region).distinct().all()
    return [i[0] for i in result]


def get_countries(db: Session, region: str=None) -> Optional[List[str]]:
    query = db.query(Recipe.country).distinct()
    if region:
        query = query.filter(Recipe.region == region)

    return [i[0] for i in query.all()]


def get_dietry_styles(db: Session) -> Optional[List[str]]:
    query = db.query(Recipe.dietary_style).distinct()
    return [i[0] for i in query.all()]


def search_recipes(db: Session, filters: RecipeFilters, skip: int = 0, limit: int = 10) -> Tuple[List[RecipeDetail], int]:
    query = db.query(Recipe)

    if filters.title:
        query = query.filter(Recipe.title.ilike(f"%{filters.title}%"))
    if filters.region:
        query = query.filter(Recipe.region == filters.region)
    if filters.country:
        query = query.filter(Recipe.country == filters.country)
    if filters.dietary_style:
        query = query.filter(Recipe.dietary_style.ilike(f"%{filters.dietary_style}%"))

    if filters.min_calories is not None:
        query = query.filter(Recipe.calories >= filters.min_calories)
    if filters.max_calories is not None:
        query = query.filter(Recipe.calories <= filters.max_calories)

    if filters.min_protein is not None:
        query = query.filter(Recipe.protein >= filters.min_protein)
    if filters.max_protein is not None:
        query = query.filter(Recipe.protein <= filters.max_protein)

    if filters.min_fat is not None:
        query = query.filter(Recipe.fat >= filters.min_fat)
    if filters.max_fat is not None:
        query = query.filter(Recipe.fat <= filters.max_fat)

    if filters.min_carb is not None:
        query = query.filter(Recipe.carbohydrates >= filters.min_carb)
    if filters.max_carb is not None:
        query = query.filter(Recipe.carbohydrates <= filters.max_carb)

    total = query.count()
    results = query.offset(skip).limit(limit).all()
    return results, total