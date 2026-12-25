-- Databricks notebook source
-- Gold layer: monthly revenue summary based on the cleaned Silver table.
-- Run after 01_Silver_Cleaning_GitHub.py.
-- Output: one row per month, persisted as a Delta table.

CREATE OR REPLACE TABLE workspace.default.verkaufsdaten_gold
USING DELTA
AS
SELECT
    DATE_FORMAT(datum, 'yyyy-MM') AS monat,
    COUNT(*) AS anzahl_bestellungen,
    ROUND(SUM(umsatz_eur), 2) AS gesamtumsatz_eur,
    ROUND(AVG(umsatz_eur), 2) AS durchschnittlicher_bestellwert_eur
FROM workspace.default.verkaufsdaten_silver
GROUP BY DATE_FORMAT(datum, 'yyyy-MM');
