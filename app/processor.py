from pyspark.sql import DataFrame
from pyspark.sql import functions as F

def get_product_category_pairs(products: DataFrame, categories: DataFrame, product_categories: DataFrame) -> DataFrame:
    """
    Returns DataFrame with pairs (product_name, category_name),
    including products without categories.
    """
    df = products.join(product_categories, products.id == product_categories.product_id, "left") \
                 .join(categories, product_categories.category_id == categories.id, "left") \
                 .select(products.name.alias("product_name"), categories.name.alias("category_name"))
    return df
