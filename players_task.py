# Databricks notebook source
from pyspark.sql import functions as F

CATALOG = "dev_sdh_db"
SRC_SCHEMA = "som"
DST_SCHEMA = "cdh"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{DST_SCHEMA}")

# COMMAND ----------

players_df = spark.table(f"{CATALOG}.{SRC_SCHEMA}.players")
shots_df = spark.table(f"{CATALOG}.{SRC_SCHEMA}.shots")

# COMMAND ----------

shooters_df = players_df.select(
    F.col("playerID").alias("shooterID"),
    F.col("name").alias("shooterName"),
)

assisters_df = players_df.select(
    F.col("playerID").cast("double").alias("assisterID"),
    F.col("name").alias("assisterName"),
)

player_stats_df = (
    shots_df
    .join(shooters_df, on="shooterID", how="left")
    .join(assisters_df, on="assisterID", how="left")
)

# COMMAND ----------

player_stats_df.write.format("delta").mode("overwrite").saveAsTable(f"{CATALOG}.{DST_SCHEMA}.player_stats")
print(f"Created table {CATALOG}.{DST_SCHEMA}.player_stats with {player_stats_df.count()} rows")
