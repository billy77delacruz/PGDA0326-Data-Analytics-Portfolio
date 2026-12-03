-- Project 6: AI-Infused SQL Analysis
-- Tool: MySQL Workbench
-- AI Assistant: ChatGPT
-- Project started: 25 November 2026

SELECT
    (SELECT COUNT(*) FROM world.country) AS total_countries,
    (SELECT COUNT(*) FROM world.city) AS total_cities,
    (SELECT COUNT(*) FROM world.countrylanguage) AS language_records;
    
    SELECT
    Continent,
    COUNT(*) AS country_count,
    SUM(Population) AS total_population
FROM world.country
GROUP BY Continent
ORDER BY total_population DESC;

SELECT
    Name AS country_name,
    Continent,
    Population
FROM world.country
ORDER BY Population DESC
LIMIT 10;

SELECT
    Name AS country_name,
    Continent,
    GNP,
    Population
FROM world.country
WHERE GNP IS NOT NULL
ORDER BY GNP DESC
LIMIT 10;

SELECT
    Name AS country_name,
    Continent,
    Population,
    GNP,
    ROUND(GNP * 1000000 / Population, 2) AS gnp_per_capita
FROM world.country
WHERE Population > 0
    AND GNP IS NOT NULL
ORDER BY gnp_per_capita DESC
LIMIT 10;

SELECT
    ci.Name AS city_name,
    co.Name AS country_name,
    co.Continent,
    ci.Population AS city_population
FROM world.city AS ci
INNER JOIN world.country AS co
    ON ci.CountryCode = co.Code
ORDER BY city_population DESC
LIMIT 10;

SELECT
    cl.Language,
    COUNT(DISTINCT co.Code) AS countries_count,
    ROUND(SUM(co.Population * cl.Percentage / 100), 0)
        AS estimated_speakers
FROM world.countrylanguage AS cl
INNER JOIN world.country AS co
    ON cl.CountryCode = co.Code
GROUP BY cl.Language
ORDER BY estimated_speakers DESC
LIMIT 10;

SELECT
    COUNT(*) AS total_countries,
    COUNT(DISTINCT Continent) AS total_continents,
    SUM(Population) AS total_world_population,
    SUM(CASE WHEN Population = 0 THEN 1 ELSE 0 END)
        AS zero_population_records,
    SUM(CASE WHEN GNP IS NULL THEN 1 ELSE 0 END)
        AS missing_gnp_records
FROM world.country;