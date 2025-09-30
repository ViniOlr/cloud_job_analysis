from botcity.web import WebBot, Browser, By
import time
import uuid
from log import logging


timeout = 60*5

def main(login_lkdn, password_lkdn, number_of_analyses, list_of_position):
    bot = WebBot()
    bot.headless = False
    bot.browser = Browser.FIREFOX
    bot.driver_path = "C:\DriverChrome\geckodriver.exe"

    qtd_tentativas = 0

    while qtd_tentativas <= 3:
        logging.info("Iniciando o bot..." if qtd_tentativas == 0 else 'Iniciando uma nova tentativa.')

        try:
            logging.info("Acessando o LinkedIn...")
            bot.browse("https://www.linkedin.com/")

            # Clicando em entrar
            logging.info("Clicando no botão de login...")
            bot.find_element('a[data-tracking-control-name="guest_homepage-basic_nav-header-signin"]').click()

            # Inserindo login e senha
            logging.info("Inserindo credenciais...")
            bot.find_element('#username').send_keys(login_lkdn)
            bot.find_element('#password').send_keys(password_lkdn)
            bot.find_element('button[aria-label="Entrar"]').click()

            # Verificação no aplicativo
            if bot.find_element('div.phone-large-img', waiting_time=3000):
                logging.warning("Favor verificar acesso no aplicativo!")
                end_time = time.time() + timeout
                while time.time() < end_time and bot.find_element('div.phone-large-img', waiting_time=1000):
                    bot.wait(1000)

            data = {}

            # Percorrendo cada cargo
            for position in list_of_position:
                bot.wait(2000)

                # Inserindo busca por cargo
                logging.info(f"Buscando vagas para o cargo: {position}")
                bot.find_element('input[aria-label="Pesquisar"]').send_keys(position)
                bot.key_enter()
                bot.wait(200)

                # Selecionando aba de vagas
                logging.info("Selecionando a aba de vagas...")
                bot.find_element('li.search-reusables__primary-filter:nth-child(1) > button:nth-child(1)').click()
                bot.wait(500)

                # Percorrendo as vagas retornadas
                position_data = {}

                while len(position_data) < number_of_analyses:
                    logging.info(f"Analisando vaga {len(position_data) + 1}...")
                    # Clicando na vaga
                    bot.find_element(f'div.scaffold-layout__list > div > ul > li:nth-of-type({len(position_data) + 1})').click()
                    bot.wait(10000)

                    # Extraindo as informações
                    title = bot.find_element('div.t-24.job-details-jobs-unified-top-card__job-title h1').text
                    description = bot.find_element('#job-details div').text.replace('\n', ' ').replace('"', '\"')

                    # Gerando ID
                    job_id = str(uuid.uuid4())

                    infos = {
                        'title': title,
                        'description': description
                    }

                    position_data[job_id] = infos

                data[position] = position_data

                # Retornando a home
                bot.find_element('li-icon[aria-label="LinkedIn"]').click()
                bot.wait(2000)

            # Gravando output
            logging.info("Gravando os resultados no arquivo output.json...")
            with open('output.json', 'w', encoding='utf-8') as f:
                f.write(str(data).replace("'", '"'))

            logging.info("Processo concluído com sucesso!")

            return data

        except Exception as e:
            logging.error(f"Ocorreu um erro: {e}")

            qtd_tentativas += 1
        finally:
            bot.stop_browser()
        logging.info("Bot finalizado.")

def not_found(label):
    logging.warning(f"Elemento não encontrado: {label}")
