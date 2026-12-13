import polars as pl

df = pl.read_csv("data/loans.csv", infer_schema_length = 10000)

print("Shape (rows , columns):" , df.shape)
print(df.schema)
print(df.null_count())