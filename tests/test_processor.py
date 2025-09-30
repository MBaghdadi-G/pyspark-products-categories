import pytest
from pyspark.sql import SparkSession
from app.processor import get_product_category_pairs

@pytest.fixture(scope="session")
def spark():
    return SparkSession.builder.master("local[1]").appName("TestApp").getOrCreate()

def test_product_category_pairs(spark):
    products = spark.createDataFrame([
        (1, "Laptop"),
        (2, "Phone"),
        (3, "Table")
    ], ["id", "name"])

    categories = spark.createDataFrame([
        (1, "Electronics"),
        (2, "Furniture")
    ], ["id", "name"])

    product_categories = spark.createDataFrame([
        (1, 1),  # Laptop -> Electronics
        (2, 1)   # Phone -> Electronics
    ], ["product_id", "category_id"])

    result = get_product_category_pairs(products, categories, product_categories)

    rows = {(r["product_name"], r["category_name"]) for r in result.collect()}

    assert ("Laptop", "Electronics") in rows
    assert ("Phone", "Electronics") in rows
    assert ("Table", None) in rows  # no category
