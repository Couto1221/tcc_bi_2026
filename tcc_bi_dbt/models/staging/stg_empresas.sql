SELECT
    cnpj_basico,
    razao_social,
    natureza_juridica,
    capital_social::numeric
    porte_empresa
FROM raw.empresas