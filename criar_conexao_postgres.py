# conexao_postgres.py
# Função para criar conexão com o PostgreSQL usando psycopg2

import psycopg2

def criar_conexao_postgres():
    """
    Cria e retorna uma conexão com o banco de dados PostgreSQL.
    Retorna None em caso de falha.
    """
    try:
        # Configurações de conexão
        usuario = "postgres"  # Usuário do banco
        senha = "wcc@2023"        # Senha do banco
        host = "127.0.0.1"     # Endereço do servidor
        porta = "5433"         # Porta padrão do PostgreSQL
        banco = "teste"   # Nome do banco de dados

        # Tentando criar a conexão
        conexao = psycopg2.connect(
            user=usuario,
            password=senha,
            host=host,
            port=porta,
            database=banco
        )

        print("Conexão estabelecida com sucesso!")
        return conexao

    except Exception as erro:
        print(f"Erro ao conectar ao PostgreSQL: {erro}")
        return None


# Demonstração de uso da função
if __name__ == "__main__":
    conexao = criar_conexao_postgres()

    if conexao:
        # Criando cursor para operações SQL
        cursor = conexao.cursor()
        print("Cursor criado. Pronto para executar comandos SQL.")

        # Encerrando a conexão
        cursor.close()
        conexao.close()
        print("Conexão encerrada.")
