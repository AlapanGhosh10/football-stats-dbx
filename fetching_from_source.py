# Databricks notebook source
import pandas as pd

CATALOG = "dev_sdh_db"
SCHEMA = "som"
BASE_URL = "https://raw.githubusercontent.com/AlapanGhosh10/Dataset/refs/heads/main/"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")

# COMMAND ----------

def write_delta_table(pdf, table_name):
    sdf = spark.createDataFrame(pdf)
    sdf.write.format("delta").mode("overwrite").saveAsTable(f"{CATALOG}.{SCHEMA}.{table_name}")
    print(f"Created table {CATALOG}.{SCHEMA}.{table_name} with {sdf.count()} rows")

# COMMAND ----------

# games.csv -> games
games_pdf = pd.read_csv(BASE_URL + "games.csv")
write_delta_table(games_pdf, "games")

# COMMAND ----------

# leagues.xls -> leagues (file content is actually CSV despite the .xls extension)
leagues_pdf = pd.read_csv(BASE_URL + "leagues.xls")
write_delta_table(leagues_pdf, "leagues")

# COMMAND ----------

# players.xls -> players (file content is actually CSV despite the .xls extension, ISO-8859-1 encoded)
players_pdf = pd.read_csv(BASE_URL + "players.xls", encoding="ISO-8859-1")
write_delta_table(players_pdf, "players")

# COMMAND ----------

# teams.xls -> teams (file content is actually CSV despite the .xls extension)
teams_pdf = pd.read_csv(BASE_URL + "teams.xls")
write_delta_table(teams_pdf, "teams")

# COMMAND ----------

# shots_part1.csv + shots_part2.csv -> merged into a single shots table
shots_part1_pdf = pd.read_csv(BASE_URL + "shots_part1.csv")
shots_part2_pdf = pd.read_csv(BASE_URL + "shots_part2.csv")
shots_pdf = pd.concat([shots_part1_pdf, shots_part2_pdf], ignore_index=True)
write_delta_table(shots_pdf, "shots")
