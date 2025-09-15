import configparser
from sqlalchemy import create_engine
from urllib.parse import quote_plus

def load_to_sql():
    config = configparser.ConfigParser()
    config.read(r'D:\DOWNLOADS\TEST 2\TEST\config.config')   # your config path

    DRIVER = quote_plus(config['ssms']['DRIVER'])
    UID = quote_plus(config['ssms']['UID'])
    PWD = quote_plus(config['ssms']['PWD'])
    DATABASE = config['ssms']['DATABASE']
    SERVER = config['ssms']['SERVER']

    connect_str = (
        f"mssql+pyodbc://{UID}:{PWD}@{SERVER}/{DATABASE}"
        f"?driver={DRIVER}&Encrypt=no&TrustServerCertificate=yes"
    )
    return create_engine(connect_str)
