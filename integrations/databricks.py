"""Run only in an authorized Databricks sandbox. Not tested here."""
def run(spark, source_table, destination_table):
    from pyspark.sql import functions as F
    df=spark.table(source_table)
    clean=(df.select("asset_id","tenant","temperature","vibration","age","load")
           .dropna().dropDuplicates()
           .filter((F.col("temperature").between(20,110)) & (F.col("vibration").between(0,12))))
    clean.write.format("delta").mode("errorifexists").saveAsTable(destination_table)
