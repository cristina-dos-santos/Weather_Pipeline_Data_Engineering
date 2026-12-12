# Pipeline ETL de Dados Meteorológicos

Projeto prático de **Engenharia de Dados** desenvolvido para fins de estudo, acompanhando o tutorial do canal [vbluuiza](http://www.youtube.com/watch?v=I8qPqbXQBDU). O objetivo é construir um pipeline ETL (_Extract, Transform, Load_) automatizado e orquestrado de ponta a ponta.

## Arquitetura e Fluxo de Dados

1. **Extração (`Extract`):** Consulta à API do **OpenWeather** via `requests` para coletar dados climáticos em tempo real (ex.: São Paulo) e armazenamento bruto em formato `.json`.
2. **Transformação (`Transform`):** Limpeza, normalização de estruturas JSON aninhadas, remoção de colunas desnecessárias, renomeação de campos e conversão de timestamps Unix para o fuso horário local (`America/Sao_Paulo`) usando **Pandas**. Persistência intermediária em `.parquet` entre tarefas.
3. **Carregamento (`Load`):** Ingestão dos dados tratados em um banco de dados relacional **PostgreSQL** utilizando **SQLAlchemy** e `psycopg2`.
4. **Orquestração e Infraestrutura:** Agendamento e execução horária automatizada através de uma DAG no **Apache Airflow** (utilizando a TaskFlow API com `@dag` e `@task`) rodando em contêineres **Docker**.

## Tecnologias Utilizadas

- **Linguagem:** Python 3.12+
- **Gerenciador de Pacotes:** `uv`
- **Manipulação de Dados:** Pandas, PyArrow (Parquet)
- **Banco de Dados:** PostgreSQL + SQLAlchemy
- **Orquestração:** Apache Airflow (TaskFlow API)
- **Conteinerização:** Docker & Docker Compose
- **Segurança:** `python-dotenv` (gerenciamento de variáveis de ambiente e chaves de API)
