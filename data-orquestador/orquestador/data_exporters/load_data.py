from mage_ai.settings.repo import get_repo_path
from mage_ai.io.config import ConfigFileLoader
from mage_ai.io.postgres import Postgres
from pandas import DataFrame
from os import path
from tqdm.auto import tqdm
import math


if 'data_exporter' not in globals():
    from mage_ai.data_preparation.decorators import data_exporter


@data_exporter
def export_data_to_postgres(data: DataFrame, **kwargs) -> None:
    schema_name = 'raw'
    table_name = 'ny_taxi_trips'
    config_path = path.join(get_repo_path(), 'io_config.yaml')
    config_profile = 'default'

    tamano = 50000
    num_chunks = math.ceil(len(data) / tamano)

    overwrite_types = {
        'vendor_id': 'INTEGER',
        'rate_code_id': 'INTEGER',
        'pu_location_id': 'INTEGER',
        'do_location_id': 'INTEGER',
        'passenger_count': 'INTEGER',
        'trip_distance': 'DOUBLE PRECISION',
        'fare_amount': 'DOUBLE PRECISION',
        'total_amount': 'DOUBLE PRECISION',
    }

    with Postgres.with_config(ConfigFileLoader(config_path, config_profile)) as loader:
        for i in tqdm(range(num_chunks)):
            inicio = i * tamano
            fin = min((i + 1) * tamano, len(data))
            chunk = data.iloc[inicio:fin]

            loader.export(
                chunk,
                schema_name,
                table_name,
                index=False,
                if_exists='replace' if i == 0 else 'append',
                overwrite_types=overwrite_types,
            )