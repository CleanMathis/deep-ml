-- Gmail signups with a tidied address
SELECT signup_id, LOWER(TRIM(email)) as email
FROM signups
where lower(trim(email)) like '%@gmail.com'
