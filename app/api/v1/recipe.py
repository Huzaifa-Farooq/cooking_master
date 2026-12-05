from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.recipe import RecipeDetail, PaginatedRecipes, RecipeFilters, FiltersMetaData
from app.crud import recipe as crud
from app.db.session import get_db

from fastapi import HTTPException


router = APIRouter()

@router.get("/list", response_model=PaginatedRecipes)
def list_recipes(filters: RecipeFilters = Depends(), skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    recipes, total = crud.search_recipes(db, skip=skip, limit=limit, filters=filters)
    return {
        "total": total,
        "items": recipes,
        "skip": skip,
        "limit": limit
    }


@router.get("/filters_metadata")
def get_filters_metadata(db: Session = Depends(get_db)) -> FiltersMetaData:
    return crud.get_filters_metadata(db)


@router.get("/regions", response_model=List[str])
def get_regions(db: Session = Depends(get_db)):
    return crud.get_regions(db)


@router.get("/subregions", response_model=List[str])
def get_subregions(db: Session = Depends(get_db)):
    return crud.get_subregions(db)


@router.get("/countries", response_model=List[str])
def get_countries(db: Session = Depends(get_db), region: str=None):
    return crud.get_countries(db, region=region)


@router.get("/dietry_styles", response_model=List[str])
def get_dietry_styles(db: Session = Depends(get_db)):
    styles = [s for s in crud.get_dietry_styles(db) if s]
    styles = [i.strip() for s in styles for i in s.split(',')]
    return list(set(styles))


@router.get("/search", response_model=PaginatedRecipes)
def search_recipes(skip: int = 0, limit: int = 10, filters: RecipeFilters = Depends(), db: Session = Depends(get_db)):
    if limit > 10:
        limit = 10
    results, total = crud.search_recipes(db, filters, skip=skip, limit=limit)
    return {
        "total": total,
        "items": results,
        "skip": skip,
        "limit": limit
    }


@router.get("/by_id/{recipe_id}", response_model=RecipeDetail)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = crud.get_recipe_by_id(db, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    
    return recipe
