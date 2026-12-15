create  table  if not exists public.board (
	id  text  primary key,
    title text, 
    content text,
    created_at  timestamptz default now()
)

insert into board (id, title, content) values ('','','')