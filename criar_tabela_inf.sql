-- ProjONE: tabela complementar 1-para-1 (foto + informacoes adicionais)
USE dbprojone;

CREATE TABLE IF NOT EXISTS tbcustomerone_inf (
    id INT PRIMARY KEY,
    foto_perfil MEDIUMBLOB,
    foto_mime VARCHAR(30),
    adic_info TEXT,
    CONSTRAINT fk_inf_cliente FOREIGN KEY (id)
        REFERENCES tbcustomerone(id)
);
