from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.cache import cached, make_key
from app.crud import recipe as crud
from app.db.session import get_db
from app.schemas.recipe import (
    FiltersMetaData,
    PaginatedRecipes,
    RecipeDetail,
    RecipeFilters,
    RecipeSummary,
)

router = APIRouter()

# TTLs in seconds.
TTL_METADATA = 60 * 60 * 24
TTL_SEARCH = 60 * 5
TTL_RECIPE = 60 * 60


@router.get("/filters_metadata", response_model=FiltersMetaData)
def get_filters_metadata(db: Session = Depends(get_db)):
    return cached(
        make_key("filters_metadata"),
        TTL_METADATA,
        lambda: crud.get_filters_metadata(db),
    )


@router.get("/regions", response_model=List[str])
def get_regions(db: Session = Depends(get_db)):
    return cached(make_key("regions"), TTL_METADATA, lambda: crud.get_regions(db))


@router.get("/subregions", response_model=List[str])
def get_subregions(db: Session = Depends(get_db)):
    return cached(make_key("subregions"), TTL_METADATA, lambda: crud.get_subregions(db))


@router.get("/countries", response_model=List[str])
def get_countries(db: Session = Depends(get_db), region: Optional[str] = None):
    return cached(
        make_key("countries", region=region),
        TTL_METADATA,
        lambda: crud.get_countries(db, region=region),
    )


@router.get("/dietary_styles", response_model=List[str])
def get_dietary_styles(db: Session = Depends(get_db)):
    return cached(
        make_key("dietary_styles"),
        TTL_METADATA,
        lambda: sorted(crud.get_dietry_styles(db)),
    )


@router.get("/search", response_model=PaginatedRecipes)
def search_recipes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=50),
    filters: RecipeFilters = Depends(),
    db: Session = Depends(get_db),
):
    key = make_key("search", skip=skip, limit=limit, **filters.model_dump())

    def compute():
        results, total = crud.search_recipes(db, filters, skip=skip, limit=limit)
        # Convert to plain dicts so the value can be stored as JSON.
        return {
            "total": total,
            "items": [
                RecipeSummary.model_validate(r).model_dump(mode="json")
                for r in results
            ],
            "skip": skip,
            "limit": limit,
        }

    return cached(key, TTL_SEARCH, compute)


@router.get("/by_id/{recipe_id}", response_model=RecipeDetail)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    def compute():
        recipe = crud.get_recipe_by_id(db, recipe_id)
        if not recipe:
            return None
        return RecipeDetail.model_validate(recipe).model_dump(mode="json")

    # Missing recipes are cached too (as null) so repeated 404s don't hit the DB.
    data = cached(make_key("recipe", recipe_id=recipe_id), TTL_RECIPE, compute)
    if data is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return data
