import pandas as pd 
import polars as pl 
from datetime import datetime 
# pip install fastparquet # Para ler


ENDERECO_DADOS = r'../Dados/'

try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()

    # df_bolsa_familia = pd.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')
    df_bolsa_familia = pl.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet')
    # print(df_bolsa_familia.head())

    df_filtrado = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    print(df_filtrado.shape)


    # print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20)) 

    final = datetime.now()
    print(f'\nTotal do tempo gasto { final - inicio}')

except Exception as e:
    print(f'Erro ao ler arquivo parquet {e}')