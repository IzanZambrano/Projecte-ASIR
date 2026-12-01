-- Migración 003: varias fuentes (PubMed, ClinicalTrials.gov, SciELO) y
-- separación entre información científica y ensayos con pacientes.
-- Solo hace falta en bases de datos creadas antes de este cambio;
-- las nuevas ya lo traen desde schema.sql. Se puede ejecutar varias veces.
--
-- Uso (en srv-app desde infra/srv-app, como administrador):
--   docker compose exec -T alpha-db sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"' \
--       < ../../database/migraciones/003-fuentes-y-tipos.sql

-- Identificador del registro en su fuente: PMID (PubMed), NCT (ClinicalTrials.gov)
-- o PID (SciELO). Junto con source_id evita duplicados dentro de cada fuente.
ALTER TABLE papers ADD COLUMN IF NOT EXISTS id_externo VARCHAR(50);

-- 'investigacion' = información de médicos y científicos (revisiones, estudios
--                   de laboratorio, modelos animales, guías...)
-- 'ensayo'        = ensayos clínicos y estudios con pacientes reales
-- NULL            = todavía sin clasificar (la ingesta lo completa)
ALTER TABLE papers ADD COLUMN IF NOT EXISTS tipo VARCHAR(20);

-- Solo para ensayos de ClinicalTrials.gov
ALTER TABLE papers ADD COLUMN IF NOT EXISTS estado_ensayo VARCHAR(40);
ALTER TABLE papers ADD COLUMN IF NOT EXISTS fase VARCHAR(60);
ALTER TABLE papers ADD COLUMN IF NOT EXISTS patrocinador TEXT;

-- Los artículos que ya había son todos de PubMed: su id_externo es el PMID
UPDATE papers SET id_externo = pmid WHERE id_externo IS NULL AND pmid IS NOT NULL;

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'papers_fuente_id_externo_key') THEN
        ALTER TABLE papers ADD CONSTRAINT papers_fuente_id_externo_key UNIQUE (source_id, id_externo);
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'papers_tipo_check') THEN
        ALTER TABLE papers ADD CONSTRAINT papers_tipo_check
            CHECK (tipo IS NULL OR tipo IN ('investigacion', 'ensayo'));
    END IF;
END
$$;

CREATE INDEX IF NOT EXISTS idx_papers_tipo ON papers (tipo);
CREATE INDEX IF NOT EXISTS idx_papers_source_id ON papers (source_id);

-- Las fuentes fiables que recomienda la asociación Proyecto Alpha.
-- Dialnet y Google Scholar no tienen API pública: la web enlaza a ellas con la
-- búsqueda ya preparada, pero no se descargan automáticamente.
INSERT INTO sources (name, url) VALUES
    ('PubMed', 'https://pubmed.ncbi.nlm.nih.gov/'),
    ('ClinicalTrials.gov', 'https://clinicaltrials.gov/'),
    ('SciELO', 'https://scielo.org/'),
    ('Dialnet', 'https://dialnet.unirioja.es/'),
    ('Google Scholar', 'https://scholar.google.es/')
ON CONFLICT (name) DO NOTHING;
