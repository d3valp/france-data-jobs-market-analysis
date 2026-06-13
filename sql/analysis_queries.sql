
-- Questions this project answers:
-- 1. Which roles pay the highest median salary?
-- 2. Which skills appear most frequently by role?
-- 3. Which French cities have the most data postings?

SELECT title, ROUND(AVG((salary_min_eur + salary_max_eur) / 2), 0) AS avg_salary_mid
FROM job_postings
GROUP BY title
ORDER BY avg_salary_mid DESC;

SELECT city, COUNT(*) AS postings
FROM job_postings
GROUP BY city
ORDER BY postings DESC;

-- Skill analysis is easier after splitting the comma-separated skills into a bridge table.
SELECT title, skill, COUNT(*) AS mentions
FROM job_skills
GROUP BY title, skill
ORDER BY title, mentions DESC;
