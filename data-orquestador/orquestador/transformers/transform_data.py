if 'transformer' not in globals():
    from mage_ai.data_preparation.decorators import transformer
if 'test' not in globals():
    from mage_ai.data_preparation.decorators import test


@transformer
def transform(data, *args, **kwargs):
    data.columns = [str(columna).lower() for columna in data.columns]

    

    data.rename(columns={
        'vendorid': 'vendor_id',
        'ratecodeid': 'rate_code_id',
        'pulocationid': 'pu_location_id',
        'dolocationid': 'do_location_id'
    }, inplace=True)



    #data['passenger_count'] = data['passenger_count'].fillna(0).astype('Int64')
    #data['rate_code_id'] = data['rate_code_id'].fillna(0).astype('Int64')

    columnas_enteras = [
        'vendor_id',
        'rate_code_id',
        'pu_location_id',
        'do_location_id',
        'passenger_count',
    ]

    for col in columnas_enteras:
        if col in data.columns:
            data[col] = data[col].fillna(-1).round().astype(int)

    print(data[columnas_enteras].dtypes)
    print(data[columnas_enteras].head())

    return data


@test
def test_output(output, *args) -> None:
    assert output is not None, 'The output is undefined'


