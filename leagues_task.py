# Databricks notebook source
CATALOG = "dev_sdh_db"
SRC_SCHEMA = "som"
DST_SCHEMA = "cdh"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{DST_SCHEMA}")

# COMMAND ----------

leagues_df = spark.table(f"{CATALOG}.{SRC_SCHEMA}.leagues")
games_df = spark.table(f"{CATALOG}.{SRC_SCHEMA}.games")

leagues_stats_df = games_df.join(leagues_df, on="leagueID", how="left")

# COMMAND ----------

leagues_stats_df.write.format("delta").mode("overwrite").saveAsTable(f"{CATALOG}.{DST_SCHEMA}.leagues_stats")
print(f"Created table {CATALOG}.{DST_SCHEMA}.leagues_stats with {leagues_stats_df.count()} rows")
