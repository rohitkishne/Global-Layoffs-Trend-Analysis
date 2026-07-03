DROP TABLE IF EXISTS layoffs;

CREATE TABLE layoffs ( 
  company VARCHAR(100), 
  location VARCHAR(100), 
  total_laid_off INT, 
  layoff_date DATE,                  
  percentage_laid_off DECIMAL(5,2), 
  industry VARCHAR(50), 
  source TEXT,                      
  stage VARCHAR(30), 
  fund DECIMAL(15,2),               
  country VARCHAR(50), 
  date_added TIMESTAMP,              
  year INT,                         
  quarter VARCHAR(10),               
  pct_total_layoffs VARCHAR(10)  
);

SET datestyle = 'ISO, DMY';

COPY layoffs 
FROM 'E:\Projects-Data-Analyst-ML\Full Stack Data Analyst Project\Global Layoff Project\Excel Quick Exploration\Layoffs_Cleaned_Data.csv' 
DELIMITER ',' 
CSV HEADER;