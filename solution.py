import pandas
import re

def is_valid_column_name(new_column: str) -> bool:
    pattern = r"^[a-zA-Z_]+$"
    return bool(re.match(pattern, new_column))


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    
    if not is_valid_column_name(new_column):
        print("Error: new column name doesn't consist of only letters and underscores.")
        return pandas.DataFrame()
    
    match = re.match(r"^ *([a-zA-Z_]+) *([-*+]) *([a-zA-Z_]+) *$", role)

    if not match:
        print("Error: role doesn't match expected format: 'column_1 operator column_2'.")
        return pandas.DataFrame()
    
    col1, operator, col2 = match.groups()
    
    if col1 not in df.columns or col2 not in df.columns:
        print("Error: role contains column name that doesn't exist in original dataframe.")
        return pandas.DataFrame()
    
    df_result = df.copy()
    if operator == "-":
        df_result[new_column] = df_result[col1] - df_result[col2]
    elif operator == "*":
        df_result[new_column] = df_result[col1] * df_result[col2]
    elif operator == "+":
        df_result[new_column] = df_result[col1] + df_result[col2]

    return df_result
