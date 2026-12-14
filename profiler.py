import polars as pl
def count_missing(df):
    result = {}
    for col in df.columns:
        missing = df[col].null_count()
        percentage = (missing/df.height)*100
        result[col] = (missing , percentage)
    return result
def profiler(file):
    df = pl.read_csv(file, infer_schema_length = 10000)
    total_rows = df.height
    print(f'File : {file}')
    print(f'Rows : {df.height} , Columns : {df.width}')
    print()
    missing_count = count_missing(df)
    for col , (missing , percent) in missing_count.items():
        print(f'{col} : {missing} ({percent:.2f}%)')

if __name__ == "__main__":
    profiler("data/loans.csv")