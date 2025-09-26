SELECT f.rfam_acc, f.rfam_id, seq_stats.max_length
FROM family f
JOIN (
    SELECT fr.rfam_acc, MAX(r.length) AS max_length
    FROM full_region fr
    JOIN rfamseq r ON fr.rfamseq_acc = r.rfamseq_acc
    WHERE r.length > 1000000   
    GROUP BY fr.rfam_acc
) AS seq_stats ON f.rfam_acc = seq_stats.rfam_acc
ORDER BY seq_stats.max_length DESC
LIMIT 15 OFFSET 120;

-- This query always gave me time out errors. I tried increasing the timeout limit but it still didn't work.