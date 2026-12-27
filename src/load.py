from psycopg import sql

def load_full_refresh(connection, data):

    if data == []:
        raise ValueError("Нет данных для загрузки")
#проходимся по всем табл
    with connection.transaction():
        with connection.cursor() as cursor:

            cursor.execute("TRUNCATE TABLE ds.ft_posting_f")

            query = """
                INSERT INTO ds.ft_posting_f (
                    oper_date,
                    credit_account_rk,
                    debet_account_rk,
                    credit_amount,
                    debet_amount
                )
                VALUES (
                    %(oper_date)s,
                    %(credit_account_rk)s,
                    %(debet_account_rk)s,
                    %(credit_amount)s,
                    %(debet_amount)s
                )
            """

            cursor.executemany(query, data)

    return len(data)


def load_upsert(connection, table_name, data, primary_keys):

    if data == []:
        raise ValueError("Нет данных для загрузки")

    columns = list(data[0].keys())

    column_names = []
    placeholders = []
    update_columns = []
    keys = []

    for column in columns:
        column_names.append(sql.Identifier(column))
        placeholders.append(sql.Placeholder(column))

        if column not in primary_keys:
            update_columns.append(
                sql.SQL("{} = EXCLUDED.{}").format(
                    sql.Identifier(column),
                    sql.Identifier(column)
                )
            )

    for key in primary_keys:
        keys.append(sql.Identifier(key))

    query = sql.SQL("""
        INSERT INTO ds.{} ({})
        VALUES ({})
        ON CONFLICT ({})
        DO UPDATE SET {}
    """).format(
        sql.Identifier(table_name),
        sql.SQL(", ").join(column_names),
        sql.SQL(", ").join(placeholders),
        sql.SQL(", ").join(keys),
        sql.SQL(", ").join(update_columns)
    )

    with connection.transaction():
        with connection.cursor() as cursor:
            cursor.executemany(query, data)

    return len(data)

