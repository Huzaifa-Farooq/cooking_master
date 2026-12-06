from sqlalchemy import func
from sqlalchemy.orm import Session, load_only
from typing import List, Optional, Tuple
from app.models.recipe import Recipe
from app.schemas.recipe import RecipeDetail, RecipeFilters, FiltersMetaData, RecipeSummary


# def create_recipe(db: Session, recipe: RecipeCreate) -> Recipe:
#     db_recipe = Recipe(**recipe.dict())
#     db.add(db_recipe)
#     db.commit()
#     db.refresh(db_recipe)
#     return db_recipe


def get_recipe_by_id(db: Session, recipe_id: int) -> Optional[RecipeDetail]:
    return db.query(Recipe).filter(Recipe.id == recipe_id).first()


def get_by_country(db: Session, country: str, skip: int = 0, limit: int = 10) -> Optional[List[RecipeDetail]]:
    return db.query(Recipe).filter(Recipe.cuisine_country == country).offset(skip).limit(limit).all()


def get_regions(db: Session) -> Optional[List[str]]:
    result = db.query(Recipe.cuisine_group).distinct().all()
    return [i[0] for i in result]


def get_subregions(db: Session) -> Optional[List[str]]:
    result = db.query(Recipe.cuisine_subregion).distinct().all()
    return [i[0] for i in result]


def get_countries(db: Session, region: str=None) -> Optional[List[str]]:
    query = db.query(Recipe.cuisine_country).distinct()
    if region:
        query = query.filter(Recipe.cuisine_subregion == region)

    countries = [i[0] for i in query.all()]
    return countries


def get_dietry_styles(db: Session) -> Optional[List[str]]:
    query = db.query(Recipe.dietary_style).distinct()
    dietry_styles = [i[0] for i in query.all() if i[0]]
    dietry_styles = [j.strip() for i in dietry_styles for j in i.split(',')]
    return list(set(dietry_styles))


# to get region: countries dict and list of dietary styles
def get_filters_metadata(db: Session) -> FiltersMetaData:
    regions = [i[0] for i in db.query(Recipe.cuisine_group).distinct().all()]
    region_country_map = {}
    for region_name in set(regions):
        region_country_map[region_name] = {}
        sub_regions = [i[0] for i in db.query(Recipe.cuisine_subregion).filter(Recipe.cuisine_group == region_name).distinct().all()]
        if not sub_regions:
            region_country_map[region_name][region_name] = [
                i[0] 
                for i in db.query(Recipe.cuisine_country).filter(Recipe.cuisine_group == region_name).distinct().all()
            ]
        else:
            for sub_region in set(sub_regions):
                countries = [i[0] for i in db.query(Recipe.cuisine_country).filter(Recipe.cuisine_subregion == sub_region).distinct().all()]
                region_country_map[region_name][sub_region] = countries

    dietary_styles_list = get_dietry_styles(db)

    return {
        "regions": region_country_map,
        "dietary_styles": dietary_styles_list
    }


def get_recipes_count_by_country(db: Session) -> List[Tuple[str, int]]:
    result = db.query(Recipe.cuisine_country, func.count(Recipe.id)).group_by(
        Recipe.cuisine_country).all()
    return result


def search_recipes(db: Session, filters: RecipeFilters, skip: int = 0, limit: int = 10) -> Tuple[List[RecipeSummary], int]:
    summary_cols = [getattr(Recipe, name) for name in RecipeSummary.model_fields]
    query = db.query(Recipe).options(
        load_only(*summary_cols)
    )

    if filters.title:
        query = query.filter(Recipe.title.ilike(f"%{filters.title}%"))
    if filters.cuisine_group:
        query = query.filter(Recipe.cuisine_group == filters.cuisine_group)
    if filters.cuisine_subregion:
        query = query.filter(Recipe.cuisine_subregion == filters.cuisine_subregion)
    if filters.cuisine_country:
        query = query.filter(Recipe.cuisine_country == filters.cuisine_country)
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

    if filters.sort_by:
        column = getattr(Recipe, filters.sort_by, None)
        if column is None:
            pass  # Invalid sort_by, ignore it
        else:
            column = column.desc() if filters.descending else column.asc()
            query = query.order_by(column)

    print(query)

    total = query.count()
    results = query.offset(skip).limit(limit).all()
    return results, total
