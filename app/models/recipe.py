from sqlalchemy import Column, Integer, String, Float, JSON, Text
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from app.db.base_class import Base


class Recipe(Base):
    __tablename__ = "recipes"

    # Identifiers
    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(String, unique=True, index=True)

    # Core info
    title = Column(String, nullable=False, index=True)
    description = Column(Text, nullable=True)
    cuisine_group = Column(String, index=True)
    cuisine_subregion = Column(String, index=True)
    cuisine_country = Column(String, index=True)
    region = Column(String, index=True)
    country = Column(String, index=True)

    # Ingredients & process
    ingredients = Column(ARRAY(JSON), nullable=False)
    instructions = Column(ARRAY(String), nullable=True)
    utensils_used = Column(ARRAY(String), nullable=True)
    temporal_process = Column(ARRAY(JSON), nullable=True)

    # Timing
    cooking_time = Column(String, nullable=True)
    preparation_time = Column(String, nullable=True)

    # Nutrition
    nutritional_profile = Column(ARRAY(JSON), nullable=True)
    calories = Column(Float, nullable=True)
    protein = Column(Float, nullable=True)
    fat = Column(Float, nullable=True)
    carbohydrates = Column(Float, nullable=True)

    # Metadata
    servings = Column(String, nullable=True)
    dietary_style = Column(String, nullable=True)
    source = Column(String, nullable=True)
    recipe_url = Column(String, nullable=True)
    rating_overall = Column(Float, nullable=True)
    rating_count = Column(Integer, nullable=True)

    # Media
    primary_image = Column(String, nullable=True)
    other_images = Column(ARRAY(String), nullable=True)

    def __str__(self):
        return f"<Recipe id={self.id} title='{self.title}' region={self.region} country={self.country}>"

    def __repr__(self):
        return self.__str__()
