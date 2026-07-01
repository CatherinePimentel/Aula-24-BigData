# import pandas as pd 
import polars as pl 
from datetime import datetime 
import matplotlib.pyplot as plt
import numpy as np



ENDERECO_DADOS = r'../Dados/'

try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()

    # Leitura Preguiçosa
    df_plano_execucao = (
        pl.scan_parquet(
        ENDERECO_DADOS + 'bolsa_familia.parquet' # Dados 
        # Delimitar as séries 
        # ---Técnica 
        # Agrupar
        # Soma 
        # Ordenar 
       )   
        
    )
    
    df_bolsa_familia = df_plano_execucao.collect()
    print(df_bolsa_familia.head())

    # df_filtrado = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    # print(df_filtrado.shape)


    # print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20)) 

    final = datetime.now()
    print(f'\nTotal do tempo gasto { final - inicio}')

except Exception as e:
    print(f'Erro ao ler arquivo parquet {e}')



try:
    # array
    array_valor_parcela = np.array (df_bolsa_familia["VALOR PARCELA"])

except Exception as e:
    print(f'Erro ao obter array {e}')

try: 
    # import matplotlib.pyplot as plt
    # pip install matplotlib
    plt.boxplot(array_valor_parcela, vert=False)
    plt.title('Distribuição Bolsa Família')
    
    final = datetime.now()
    print(f'n/Total de tempo gasto {final - inicio }')
    plt.show()

except Exception as e:
    print(f'Erro ao plotar grafico {e}')