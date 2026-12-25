-- Databricks notebook source
-- Optional queries for exploration and dashboard preparation.
-- These queries only read data; they do not create or overwrite tables.

-- 1) Inspect the persisted monthly Gold results.
SELECT *
FROM workspace.default.verkaufsdaten_gold
ORDER BY monat;

-- COMMAND ----------

-- 2) Monthly revenue trend (line chart).
SELECT monat, gesamtumsatz_eur
FROM workspace.default.verkaufsdaten_gold
ORDER BY monat;

-- COMMAND ----------

-- 3) Revenue by city (bar chart).
-- City is available in Silver, not in the monthly Gold table.
SELECT
    stadt,
    ROUND(SUM(umsatz_eur), 2) AS gesamtumsatz_eur
FROM workspace.default.verkaufsdaten_silver
GROUP BY stadt
ORDER BY gesamtumsatz_eur DESC;
