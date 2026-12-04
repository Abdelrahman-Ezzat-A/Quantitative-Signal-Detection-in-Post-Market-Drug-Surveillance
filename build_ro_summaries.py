import pyarrow.parquet as pq
import os

def split_parquet(file_path, output_dir, batch_size=25000):

    os.makedirs(output_dir, exist_ok=True)

    parquet_file = pq.ParquetFile(file_path)

    for i, batch in enumerate(
        parquet_file.iter_batches(batch_size=batch_size)
    ):
        output_path = os.path.join(
            output_dir, f"part_{i+1}.parquet"
        )

        pq.write_table(
            batch,
            output_path,
            compression="snappy"
        )

        print(f"Created: {output_path}")


split_parquet("DEMO_pbi.parquet", "DEMO_pbi")

split_parquet("DRUG_pbi.parquet", "DRUG_pbi")