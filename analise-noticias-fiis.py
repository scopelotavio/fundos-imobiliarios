import requests
#from bs4 import BeautifulSoup
import pandas as pd

def perspectiva_fiis():
    """
    Função principal para buscar notícias de uma lista de FIIs
    e salvar os resultados em um arquivo CSV.
    """
    # Lista de Fundos Imobiliários para buscar as notícias
    fiis_para_analisar = ['VISC11']
    
    # Lista vazia para armazenar os dados de todos os fundos
    lista_de_dados = []
    
    print("Iniciando a busca de notícias...")
    for fii in fiis_para_analisar:
        url = f'https://www.fundamentus.com.br/fii_{fii.lower()}.php'
        print(f"\nBuscando notícias para {fii}...")
        
        try:
            resposta = requests.get(url)
            resposta.raise_for_status()
            sopa = BeautifulSoup(resposta.text, 'html.parser')
            
            tabela_noticias = sopa.find('table', class_='tabela')
            
            if tabela_noticias:
                linhas = tabela_noticias.find_all('tr')[1:]
                
                for linha in linhas:
                    colunas = linha.find_all('td')
                    if len(colunas) >= 2:
                        data = colunas[0].text.strip()
                        noticia_tag = colunas[1].find('a')
                        
                        if noticia_tag:
                            titulo = noticia_tag.text.strip()
                            link = noticia_tag['href']
                            
                            dicionario_noticia = {
                                'Fundo': fii,
                                'Data': data,
                                'Título': titulo,
                                'Link': link
                            }
                            lista_de_dados.append(dicionario_noticia)
        
        except requests.exceptions.RequestException as e:
            print(f"  - Erro ao buscar notícias para {fii}: {e}")

    print("\nBusca de notícias finalizada.")

    if lista_de_dados:
        df_noticias = pd.DataFrame(lista_de_dados)
        
        nome_arquivo = 'noticias_fiis.csv'
        df_noticias.to_csv(nome_arquivo, index=False, encoding='utf-8-sig')
        
        print(f"Dados salvos com sucesso no arquivo '{nome_arquivo}'.")
        print(f"O arquivo contém {len(df_noticias)} notícias.")
    else:
        print("Nenhuma notícia foi encontrada. O arquivo CSV não foi criado.")

if __name__ == "__main__":
    perspectiva_fiis()