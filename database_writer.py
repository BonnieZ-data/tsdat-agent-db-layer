import sqlite3
from pathlib import Path
import xarray as xr


DB_NAME = "tsdat_agent.db"


def write_dataset_to_sqlite(ds: xr.Dataset, source_name: str, source_path: str = ""):
    """
    Write a standardized xarray Dataset into the SQLite database.

    This function is intended to be called after a Tsdat pipeline has
    produced a standardized dataset.
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO datasets (file_name, source_path)
        VALUES (?, ?)
        """,
        (source_name, source_path),
    )
    dataset_id = cursor.lastrowid

    for var_name in ds.data_vars:
        var = ds[var_name]

        cursor.execute(
            """
            INSERT INTO variables (dataset_id, variable_name, unit, description)
            VALUES (?, ?, ?, ?)
            """,
            (
                dataset_id,
                var_name,
                str(var.attrs.get("units", "")),
                str(var.attrs.get("long_name", "")),
            ),
        )
        variable_id = cursor.lastrowid

        if "time" not in var.coords:
            continue

        times = var["time"].values
        values = var.values

        for t, v in zip(times, values):
            cursor.execute(
                """
                INSERT INTO observations (variable_id, time, value)
                VALUES (?, ?, ?)
                """,
                (variable_id, str(t), float(v)),
            )

    conn.commit()
    conn.close()


def write_netcdf_to_sqlite(file_path: str):
    """
    Helper function for testing with an existing NetCDF file.
    """
    file_path = Path(file_path)
    ds = xr.open_dataset(file_path)

    write_dataset_to_sqlite(
        ds=ds,
        source_name=file_path.name,
        source_path=str(file_path),
    )

    print("Dataset written to SQLite successfully.")


if __name__ == "__main__":
    write_netcdf_to_sqlite("sample.nc")