USE ikea_data;

-- SELECT* from first_year limit 100;
--  SELECT* from second_year limit 100;

USE ikea_data;

CREATE TABLE retail_all AS
SELECT * FROM first_year
UNION ALL
SELECT * FROM second_year;

ALTER TABLE retail_all 
MODIFY price DECIMAL(10,2);

ALTER TABLE retail_all 
MODIFY quantity INT;

ALTER TABLE retail_all CHANGE `Customer ID` customer_id VARCHAR(50);


-- time to check

SELECT COUNT(*) as missing_id
FROM retail_all
 WHERE customer_id is NULL;

SELECT COUNT(*) as negative 
FROM retail_all
WHERE quantity <=0;

SELECT COUNT(*) as missing_description
FROM retail_all
WHERE description is null;

-- find duplicates
SELECT invoice , stockcode , description , quantity , invoicedate , price, customer_id , country , count(*) as exact_dupe_count
FROM retail_all
GROUP by invoice , stockcode , description , quantity , invoicedate , price, customer_id , country
HAVING COUNT(*) >1;


-- remove duplicates and put into new clean table



CREATE TABLE retail_cleaned AS
WITH RankedData AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY invoice, stockcode, description, quantity, invoicedate, price, customer_id, country
               ORDER BY invoicedate
           ) AS row_num
    FROM retail_all
)
SELECT 
    invoice, stockcode, description, quantity, invoicedate, price, customer_id, country
FROM RankedData
WHERE row_num = 1;




SELECT* FROM retail_cleaned;

SELECT COUNT(*) AS total_with_duplicates FROM retail_all;
SELECT COUNT(*) AS clean_total_rows FROM retail_cleaned;


SELECT invoice , stockcode , description , quantity , invoicedate , price, customer_id , country , count(*) as exact_dupe_count
FROM retail_cleaned
GROUP by invoice , stockcode , description , quantity , invoicedate , price, customer_id , country
HAVING COUNT(*) >1;



