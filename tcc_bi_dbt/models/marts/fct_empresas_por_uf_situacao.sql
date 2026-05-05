SELECT
    est.uf,
    d.descricao AS situacao_cadastral,
    COUNT(*) AS total_empresas,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY est.uf),
        2
    ) AS percentual_estado
FROM {{ ref('stg_estabelecimentos') }} est
LEFT JOIN {{ ref('dim_situacao_cadastral') }} d
    ON est.situacao_cadastral = d.codigo
GROUP BY
    est.uf,
    d.descricao