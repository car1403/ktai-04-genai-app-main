create table if not exists public.item (
	id  text  primary key,
    name text, 
    price  int,
    rate   nermaric(5,2)
    created_at  timestamptz default now(),
	updated_at  timestamptz default now(),
)