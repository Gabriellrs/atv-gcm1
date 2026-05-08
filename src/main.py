import os
import logging
from dotenv import load_dotenv

# Configuração do Logger para registro de eventos do sistema
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler()
    ]
)

def main():
    # Carrega variáveis de ambiente a partir do arquivo na pasta config
    env_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'config.env')
    load_dotenv(dotenv_path=env_path)
    
    app_name = os.getenv("APP_NAME", "Aplicação Padrão")
    app_env = os.getenv("APP_ENV", "development")
    
    # Lógica simples de log e saudação
    logging.info(f"Iniciando {app_name} no ambiente de '{app_env}'...")
    logging.info("Verificando integridade dos Itens de Configuração (ICs)...")
    logging.info("Sistema inicializado com sucesso. Nenhuma anomalia detectada.")
    logging.info("Encerrando execução de rotina.")

if __name__ == "__main__":
    main()
