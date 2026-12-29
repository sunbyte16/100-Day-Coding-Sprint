SELECT
    s.name,
    DATEDIFF('2024-06-01', s.last_checkup) AS days_since_checkup,
    sm.sample_id,
    REPLACE(sm.genetic_code, 'MUT-', 'GENE-') AS clean_code
FROM survivors s
JOIN samples sm
    ON s.survivor_id = sm.survivor_id
WHERE
    DATEDIFF('2024-06-01', s.last_checkup) > 180
    AND sm.collection_date BETWEEN '2024-03-03' AND '2024-06-01'
ORDER BY
    days_since_checkup DESC,
    sm.collection_date DESC;
