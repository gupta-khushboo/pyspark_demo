from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    input_path = base_dir / "data" / "sample_sales.csv"

    spark = (
        SparkSession.builder.master("local[*]")
        .appName("PySparkLocalDemo")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.ui.showConsoleProgress", "false")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("WARN")

    df = spark.read.option("header", True).csv(str(input_path))
    df = df.withColumn("amount", F.col("amount").cast("double"))

    summary_df = (
        df.groupBy("region")
        .agg(F.sum("amount").alias("total_sales"), F.count("*").alias("orders"))
        .orderBy(F.desc("total_sales"))
    )

    summary_df.show(truncate=False)
    print("Spark demo completed successfully.")
    spark.stop()


if __name__ == "__main__":
    main()
