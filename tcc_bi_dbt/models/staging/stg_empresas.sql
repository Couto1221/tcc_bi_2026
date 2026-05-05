SELECT
    cnpj_basico,
    razao_social,
    natureza_juridica,
    REPLACE(capital_social, ',', '.')::numeric as capital_social,
    porte_empresa
FROM raw.empresas