from typing import List, Optional, Tuple

from sqlalchemy.orm import Session

from app.repositories.recipe import RecipeRepository
from app.schemas.recipe import FiltersMetaData, RecipeDetail, RecipeFilters, RecipeSummary


class RecipeService:
    """Business/application operations for recipes."""

    def __init__(self, db: Session):
        self.repository = RecipeRepository(db)

    def get_recipe_by_id(self, recipe_id: int) -> Optional[RecipeDetail]:
        recipe = self.repository.get_by_id(recipe_id)
        return RecipeDetail.model_validate(recipe) if recipe else None

    def get_by_country(self, country: str, skip: int = 0, limit: int = 10) -> List[RecipeSummary]:
        recipes = self.repository.get_by_country(country, skip, limit)
        return [RecipeSummary.model_validate(recipe) for recipe in recipes]

    def get_regions(self) -> List[str]:
        return self.repository.get_regions()

    def get_subregions(self) -> List[str]:
        return self.repository.get_subregions()

    def get_countries(self, region: Optional[str] = None) -> List[str]:
        return self.repository.get_countries(region)

    def get_dietary_styles(self) -> List[str]:
        return self.repository.get_dietary_styles()

    def get_filters_metadata(self) -> FiltersMetaData:
        return FiltersMetaData.model_validate(self.repository.get_filters_metadata())

    def get_recipes_count_by_country(self) -> List[tuple]:
        return self.repository.count_by_country()

    def search_recipes(
        self,
        filters: RecipeFilters,
        skip: int = 0,
        limit: int = 10,
    ) -> Tuple[List[RecipeSummary], int]:
        results, total = self.repository.search(filters, skip, limit)
        return [RecipeSummary.model_validate(recipe) for recipe in results], total
