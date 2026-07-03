-- Fetch All Data
select * from layoffs;

-- View Ony Schema Column Information

Select column_name
from Information_schema.columns
where table_name='layoffs';

-- NULL Rows Remove
Delete from layoffs
where total_laid_off is null;

-- Layoffs Cleaned Data Fetch 
CREATE VIEW Layoffs_Data_for_Python_Analysis AS
SELECT * from layoffs;

-- Query 1 - Year-Wise Trend
CREATE VIEW Year_Wise_Trend AS
SELECT
	year,
	SUM(total_laid_off) as Total_Layoffs,
	COUNT(Distinct company) as Companies_Affected
FROM layoffs
GROUP BY year
ORDER BY year;

-- Query 2 - Industry-Wise Ranking
CREATE VIEW Industry_Wise_Layoffs AS
SELECT industry,
	SUM(total_laid_off) as Total_Layoffs,
	COUNT(*) as layoffs_event
FROM layoffs
GROUP BY industry
ORDER BY Total_Layoffs Desc
LIMIT 10;

-- Query 3 - Country-Wise Concentration
CREATE VIEW Country_Wise_Layoffs AS
SELECT country,
	SUM(total_laid_off) as Total_Layoffs
FROM layoffs
GROUP BY country
ORDER BY Total_Layoffs Desc
LIMIT 10;

-- Query 4 - Well-funded companies that still laid off staff
CREATE VIEW Well_Funded_Companies_Laidoffs AS
SELECT company,
	max(fund) as fund_raised_in_millions,
	sum(total_laid_off) as total_layoffs
FROM layoffs
WHERE fund > 1000
GROUP BY company
ORDER BY fund_raised_in_millions Desc
LIMIT 10;

-- Save All the Queries Output as CSV

COPY (SELECT * FROM Well_Funded_Companies_Laidoffs)
TO 'E:\Projects-Data-Analyst-ML\Full Stack Data Analyst Project\Global Layoff Project\SQL Structured Storage and Aggregation\Well_Funded_Companies_Laidoffs.csv'
WITH CSV HEADER;

COPY (SELECT * FROM Country_Wise_Layoffs)
TO 'E:\Projects-Data-Analyst-ML\Full Stack Data Analyst Project\Global Layoff Project\SQL Structured Storage and Aggregation\Country_Wise_Layoffs.csv'
WITH CSV HEADER;

COPY (SELECT * FROM Industry_Wise_Layoffs)
TO 'E:\Projects-Data-Analyst-ML\Full Stack Data Analyst Project\Global Layoff Project\SQL Structured Storage and Aggregation\Industry_Wise_Layoffs.csv'
WITH CSV HEADER;

COPY (SELECT * FROM Year_Wise_Trend)
TO 'E:\Projects-Data-Analyst-ML\Full Stack Data Analyst Project\Global Layoff Project\SQL Structured Storage and Aggregation\Year_Wise_Trend.csv'
WITH CSV HEADER;

COPY (SELECT * FROM Layoffs_Data_for_Python_Analysis)
TO 'E:\Projects-Data-Analyst-ML\Full Stack Data Analyst Project\Global Layoff Project\SQL Structured Storage and Aggregation\Layoffs_Data_for_Python_Analysis.csv'
WITH CSV HEADER;






