
create table if not exists logs.process_log(
	run_id serial primary key,
	process_name text not null,
	table_name text not null,
	datetime_start timestamp not null,
	datetime_end timestamp,
	status text not null check(status in('running','success','failed')),
	rows_inserted integer,
	error_type text,
	error_message text
);