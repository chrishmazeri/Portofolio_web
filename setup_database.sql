-- 1. Création de la table 'projects'
CREATE TABLE IF NOT EXISTS projects (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    technology VARCHAR(50),
    url VARCHAR(200)
);

-- 2. Insertion de quelques données pour tester
INSERT INTO projects (title, description, technology, url)
VALUES 
('Mon Portfolio', 'Site web personnel pour présenter mes projets', 'HTML, CSS, Python', 'https://github.com/mon-repo'),
('Analyse de Données', 'Projet de data science sur les ventes', 'Pandas, Matplotlib', 'https://github.com/mon-repo-data');

-- 3. Vérification : Afficher les projets créés
SELECT * FROM projects;

