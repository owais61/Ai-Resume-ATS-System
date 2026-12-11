create table analyses (
  id bigint generated always as identity primary key,
  user_id uuid not null,
  filename text,
  ats_score float,
  keyword_match float,
  missing_keywords jsonb,
  created_at timestamptz default now(),
  analysis_result jsonb
);
alter table analyses enable row level security;
