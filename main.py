from dotenv import load_dotenv
import os
import bot
from analyze_data import analyze_cloud_requirements
import json

with open('bot.log', 'w', encoding='utf-8') as log_file:
    log_file.write('')

def print_analise(analysis_result):
    # Exibir os resultados
    print("Análise de Exigências de Computação em Nuvem:")
    print(f"Total de cargos analisados: {analysis_result['total_cargos']}")
    print(f"Total de vagas analisadas: {analysis_result['total_vagas']}")
    print(f"Vagas que mencionam computação em nuvem: {analysis_result['vagas_com_cloud']}")
    print("Provedores de nuvem mencionados:")
    for provider, count in analysis_result['provedores_mencionados'].items():
        print(f"  {provider}: {count} menções")

    # Salvar os resultados em um arquivo JSON
    try:
        with open('cloud_analysis.json', 'w', encoding='utf-8') as f:
            json.dump(analysis_result, f, ensure_ascii=False, indent=4)
    
    except Exception as e:
        print(str(e))

load_dotenv()

login_lkdn = os.getenv("LOGIN_LKDN") or input('Digite o login do LinkedIn: ')
password_lkdn = os.getenv("PASSWORD_LKDN") or input('Digite a senha do LinkedIn: ')
number_of_analyses = os.getenv("NUMBER_OF_ANALYSES") or input('Digite a quantidade de analises por vaga: ')
number_of_analyses = int(number_of_analyses)

list_of_position = ['Desenvolvedor Front-End', 
                    'Desenvolvedor Back-End',
                    'Engenheiro de Dados Júnior',
                    'Analista de Automação Python',
                    'Engenheiro de Software',
                    'Cientista de Dados',
                    'Administrador de Sistemas',
                    'Especialista em Segurança da Informação',
                    'Analista de Suporte Técnico',
                    'Arquiteto de Soluções',
                    'Desenvolvedor Mobile',
                    'DevOps Engineer',
                    'Analista de Banco de Dados',
                    'Engenheiro de Machine Learning',
                    'Analista de Redes']

data = bot.main(login_lkdn, password_lkdn, number_of_analyses, list_of_position)
if data:
    analyze = analyze_cloud_requirements(data)
    print_analise(analyze)