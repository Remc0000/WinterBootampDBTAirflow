"""Generate the importable Fabric notebook from the checked-in Spark SQL."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def cell(kind, text):
    result = {"cell_type": kind, "metadata": {}, "source": text.splitlines(keepends=True)}
    if kind == "code":
        result.update(execution_count=None, outputs=[])
    return result


def build():
    ddl = (ROOT / "sql/01_create_seed_tables.sql").read_text()
    load = (ROOT / "sql/02_load_seed_data.sql").read_text()
    cells = [
        cell("markdown", "# Load the sales Lakehouse\n\n"
             "Attach your schema-enabled `sales_lakehouse` as the default Lakehouse "
             "before running. Use the small compute settings in the README. "
             "This notebook creates and loads only the three `seed` Delta tables. "
             "It never deletes or overwrites existing data.\n"),
        cell("code", "%%configure\n" + json.dumps({
            "driverCores": 4,
            "executorCores": 4,
            "driverMemory": "28g",
            "executorMemory": "28g",
            "numExecutors": 1,
            "conf": {
                "spark.fabric.pool.name": "SalesLabSmall",
                "spark.dynamicAllocation.enabled": "true",
                "spark.dynamicAllocation.minExecutors": "1",
                "spark.dynamicAllocation.maxExecutors": "1",
                "spark.sql.shuffle.partitions": "2",
            },
        }, indent=2) + "\n"),
        cell("code", "context = notebookutils.runtime.context\n"
             "if context.get('defaultLakehouseName') != 'sales_lakehouse':\n"
             "    raise RuntimeError('Attach sales_lakehouse as the default Lakehouse before running.')\n"
             "spark.conf.set('spark.sql.shuffle.partitions', '2')\n"),
    ]
    for statement in ddl.split(";"):
        if statement.strip():
            cells.append(cell("code", "%%sql\n" + statement.strip() + ";\n"))
    sources = re.findall(
        r"MERGE INTO seed\.(\w+) AS target\s+USING \((SELECT \* FROM VALUES.*?"
        r" AS sample\(.*?\))\) AS source",
        load, re.DOTALL,
    )
    if len(sources) != 3:
        raise ValueError("Expected exactly three sample MERGE sources")
    expected = {
        table: query
        for table, query in sources
    }
    cells.append(cell("code",
        "expected_queries = " + repr(expected) + "\n"
        "for table, query in expected_queries.items():\n"
        "    expected = spark.sql(query)\n"
        "    actual = spark.table(f'seed.{table}').select(*expected.columns)\n"
        "    if actual.exceptAll(expected).limit(1).count():\n"
        "        raise RuntimeError(f'seed.{table} contains different or duplicate rows. '\n"
        "                           'No sample rows were loaded; inspect existing data.')\n"))
    for statement in load.split(";"):
        if statement.strip():
            cells.append(cell("code", "%%sql\n" + statement.strip() + ";\n"))
    cells.append(cell("code",
        "for table, query in expected_queries.items():\n"
        "    expected = spark.sql(query)\n"
        "    actual = spark.table(f'seed.{table}').select(*expected.columns)\n"
        "    if (actual.exceptAll(expected).limit(1).count()\n"
        "            or expected.exceptAll(actual).limit(1).count()):\n"
        "        raise RuntimeError(f'Sample verification failed for seed.{table}')\n"
        "    print(f'seed.{table}: {actual.count()} verified rows')\n"
        "display(spark.sql('SELECT COUNT(*) AS orders, '\n"
        "                  'SUM(o.quantity * p.unit_price) AS revenue '\n"
        "                  'FROM seed.orders o JOIN seed.products p '\n"
        "                  'ON o.product_id = p.product_id'))\n"))
    notebook = {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {
                "display_name": "Synapse PySpark",
                "language": "python",
                "name": "synapse_pyspark",
            },
            "language_info": {"name": "python"},
        },
        "cells": cells,
    }
    for index, value in enumerate(cells):
        value["id"] = f"sales-load-{index:02d}"
    output = ROOT / "notebooks/load_sales_lakehouse.ipynb"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(notebook, indent=2) + "\n", encoding="utf-8")
    return output


if __name__ == "__main__":
    print(build())
