TABLES = {
    "ft_balance_f": {
        "file_path": "data/ft_balance_f.csv",
        "encoding": "utf-8",
        "delimiter": ";",
        "date_format": "%d.%m.%Y",
        "date_columns": ["on_date"],
        "int_columns": ["account_rk", "currency_rk"],
        "decimal_columns": ["balance_out"],
        "primary_keys": ["on_date", "account_rk"],
        "load_strategy": "upsert"
    },

    "ft_posting_f": {
        "file_path": "data/ft_posting_f.csv",
        "encoding": "utf-8",
        "delimiter": ";",
        "date_format": "%d-%m-%Y",
        "date_columns": ["oper_date"],
        "int_columns": ["credit_account_rk", "debet_account_rk"],
        "decimal_columns": ["credit_amount", "debet_amount"],
        "primary_keys": [],
        "load_strategy": "full_refresh"
    },

    "md_account_d": {
        "file_path": "data/md_account_d.csv",
        "encoding": "utf-8",
        "delimiter": ";",
        "date_format": "%Y-%m-%d",
        "date_columns": ["data_actual_date", "data_actual_end_date"],
        "int_columns": ["account_rk", "currency_rk"],
        "decimal_columns": [],
        "primary_keys": ["data_actual_date", "account_rk"],
        "load_strategy": "upsert"
    },

    "md_currency_d": {
        "file_path": "data/md_currency_d.csv",
        "encoding": "cp1252",
        "delimiter": ";",
        "date_format": "%Y-%m-%d",
        "date_columns": ["data_actual_date", "data_actual_end_date"],
        "int_columns": ["currency_rk"],
        "decimal_columns": [],
        "primary_keys": ["currency_rk", "data_actual_date"],
        "load_strategy": "upsert"
    },

    "md_exchange_rate_d": {
        "file_path": "data/md_exchange_rate_d.csv",
        "encoding": "utf-8",
        "delimiter": ";",
        "date_format": "%Y-%m-%d",
        "date_columns": ["data_actual_date", "data_actual_end_date"],
        "int_columns": ["currency_rk"],
        "decimal_columns": ["reduced_cource"],
        "primary_keys": ["data_actual_date", "currency_rk"],
        "load_strategy": "upsert"
    },

    "md_ledger_account_s": {
        "file_path": "data/md_ledger_account_s.csv",
        "encoding": "utf-8",
        "delimiter": ";",
        "date_format": "%Y-%m-%d",
        "date_columns": ["start_date", "end_date"],
        "int_columns": [
            "section_number",
            "ledger1_account",
            "ledger_account"
        ],
        "decimal_columns": [],
        "primary_keys": ["ledger_account", "start_date"],
        "load_strategy": "upsert"
    }
}