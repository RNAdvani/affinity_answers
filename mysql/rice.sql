SELECT t.species, r.accession, r.length
FROM rfamseq r
JOIN taxonomy t ON r.ncbi_id = t.ncbi_id
WHERE t.species LIKE 'Oryza%'  -- Got stuck here 
ORDER BY r.length DESC
LIMIT 1;

-- Oryza granulata	SPHZ02000001	80745213
