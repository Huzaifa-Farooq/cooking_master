from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Dict


class RecipeBase(BaseModel):
    title: str
    cuisine_group: Optional[str] = None
    cuisine_subregion: Optional[str] = None
    cuisine_country: Optional[str] = None
    region: Optional[str] = None
    country: Optional[str] = None
    description: Optional[str] = None

    ingredients: List[Dict]
    instructions: Optional[List[str]] = None
    cooking_time: Optional[str] = None
    preparation_time: Optional[str] = None

    servings: Optional[str] = None
    rating_overall: Optional[float] = 0.0
    rating_count: Optional[int] = 0

    # Nutrition (flattened: only key numbers)
    calories: Optional[float] = None
    protein: Optional[float] = None
    fat: Optional[float] = None
    carbohydrates: Optional[float] = None


# Full schema (for detail pages / API response)
class RecipeDetail(RecipeBase):
    id: int
    recipe_id: Optional[str] = None
    utensils_used: Optional[List[str]] = None
    dietary_style: Optional[str] = None
    nutritional_profile: Optional[List[Dict]] = None
    temporal_process: Optional[List[Dict]] = None

    source: Optional[str] = None
    primary_image: Optional[str] = None
    other_images: Optional[List[str]] = None

    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True
    )


class PaginatedRecipes(BaseModel):
    items: List[RecipeDetail]
    total: int
    skip: int
    limit: int


class RecipeFilters(BaseModel):
    country: Optional[str] = None
    region: Optional[str] = None
    title: Optional[str] = None
    cuisine: Optional[str] = None
    dietary_style: Optional[str] = None
    min_calories: Optional[float] = None
    max_calories: Optional[float] = None
    min_protein: Optional[float] = None
    max_protein: Optional[float] = None
    min_fat: Optional[float] = None
    max_fat: Optional[float] = None
    min_carb: Optional[float] = None
    max_carb: Optional[float] = None
    sort_by: Optional[str] = None
    descending: Optional[bool] = False
