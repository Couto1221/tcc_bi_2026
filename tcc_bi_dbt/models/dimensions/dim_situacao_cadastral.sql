SELECT * FROM (
    VALUES
        ('01', 'NULA'),
        ('02', 'ATIVA'),
        ('03', 'SUSPENSA'),
        ('04', 'INAPTA'),
        ('08', 'BAIXADA')
) AS t(codigo, descricao)