# PySpark Local Demo

This project gives you a simple PySpark example that you can run on your local machine.

## What it does

The script:
- creates a local Spark session,
- reads sample sales data from the `data` folder,
- aggregates total sales by region, and
- writes the result to the `output` folder.

## Prerequisites

1. Install Python 3.10 or 3.11.
2. Install Java 11 or 17 and make sure `JAVA_HOME` points to it.
   - On Windows, a common option is Adoptium/OpenJDK.
3. Open a terminal in this folder.

## Setup on Windows

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks scripts, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## Run the demo

```powershell
python src/pyspark_demo.py
```

You should see a summary table in the terminal and an output folder created at `output/sales_summary`.

## Files in this project

- `data/sample_sales.csv` - sample input data
- `src/pyspark_demo.py` - main PySpark script
- `requirements.txt` - Python dependencies



## Install Java sdk and run below commands in PowerShell
$javaPath = "C:\Program Files\Java\jdk-17"
[Environment]::SetEnvironmentVariable("JAVA_HOME", $javaPath, "User")
[Environment]::SetEnvironmentVariable("Path", $env:Path + ";%JAVA_HOME%\bin", "User")