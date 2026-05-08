# Sistema de Gerência de Configuração (GCM)

## Descrição do Projeto
Este repositório serve como um modelo base padronizado sob os princípios de Gerência de Configuração de Software (GCM). Ele foi projetado para demonstrar as melhores práticas de organização de artefatos, controle de versão e rastreabilidade de Itens de Configuração (ICs), conforme especificado em um Plano de Gerência de Configuração (PGC).

## Estrutura do Repositório
- `/src`: Contém o código-fonte principal da aplicação e seus submódulos.
- `/docs`: Documentação técnica, manuais e mapas de configuração do sistema.
- `/config`: Arquivos de configuração de ambiente essenciais para diferentes estágios (dev, homolog, prod).
- `/scripts`: Scripts auxiliares de automação de build, testes e deploy.

## Pré-requisitos
- Python 3.8 ou superior
- Git para controle de versão
- Gerenciador de pacotes `pip`

## Como Executar
1. Instale as dependências listadas:
   ```bash
   pip install -r requirements.txt
   ```

2. Execute o script principal:
   ```bash
   python src/main.py
   ```

## Controle de Versão
As políticas de versionamento e a lista oficial de Itens de Configuração (ICs) deste projeto podem ser encontradas no arquivo [CONFIG_MAP.md](CONFIG_MAP.md).
