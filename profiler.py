import polars as pl
def count_missing(df):
    result = {}
    for col in df.columns:
        missing = df[col].null_count()
        percentage = (missing/df.height)*100
        result[col] = (missing , percentage)
    return result
def profiler(file , separator = ","):
    df = pl.read_csv(file, separator=separator , infer_schema_length = 10000)
    total_rows = df.height
    print(f'File : {file}')
    print(f'Rows : {df.height} , Columns : {df.width}')
    print()
    missing_count = count_missing(df)
    for col , (missing , percent) in missing_count.items():
        print(f'{col} : {missing} ({percent:.2f}%)')
    disguise_nulls = find_disguise_nulls(df)
    if not disguise_nulls:
        print("No such disguise nulls")
    else:
        for col , value in disguise_nulls.items():
            print(f'{col} : {value}')
Suspects = ["unknown", "-" , "" , "none" ,"null"]
def find_disguise_nulls(df):
    result = {}
    number_suspects = 0 
    for col in df.columns:
        if df[col].dtype == pl.String:
            cleaned = df[col].str.strip_chars().str.to_lowercase()
            number_suspects = cleaned.is_in(Suspects).sum()
            if number_suspects > 0:
                result[col] = number_suspects
    return result
if __name__ == "__main__":
    profiler("data/loans.csv")
