CREATE TABLE IF NOT EXISTS stg_competencies (
    comp_id text PRIMARY KEY,
    comp_name text,
    comp_name_norm text,
    category text,
    reg_lead text,
    reg_lead_norm text,
    short_desc text,
    status text,
    comment text,
    source_page text
)