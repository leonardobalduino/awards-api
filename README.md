# Awards API

API RESTful para consulta de dados da categoria **Pior Filme** (Worst Picture) do **Golden Raspberry Awards**.

## Executar localmente

```bash
python3 -m venv venv
source venv/bin/activate
make install
make run
```

## Pré-commit

```bash
make precommit-install
make precommit-run
```

## Configuração do CSV

A aplicação lê o caminho do CSV a partir da configuração `csv_file_path` em [src/core/config.py](src/core/config.py) e carrega variáveis de ambiente do arquivo [`.env`](.env).

Por padrão o caminho é `data/movielist.csv`. Para usar outro arquivo, defina a variável de ambiente `CSV_FILE_PATH` ou adicione-a ao arquivo [`.env`](.env):

Exemplo de arquivo `.env`:

```env
CSV_FILE_PATH=data/movielist.csv
```

Ou exportando no shell antes de executar:

```bash
export CSV_FILE_PATH=/caminho/para/meu/movielist.csv
make run
```


> **Windows (PowerShell):**
> ```powershell
> python -m venv venv
> venv\Scripts\Activate.ps1
> ```

> **Desativar a venv:**
> ```bash
> deactivate
> ```

## Executar testes

```bash
make test
```

## Cobertura

```bash
make coverage
```

## Segurança

```bash
make security
```

Executa o **bandit** (análise estática de segurança no código-fonte) com severidade média/alta.

```bash
make safety
```

Executa o **safety** (verificação de vulnerabilidades nas dependências).

## Docker

```bash
docker compose up --build
```

## Documentação da API

Após iniciar a aplicação, a documentação interativa está disponível em:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Exemplo de requisição

```bash
curl -X 'GET' \
	'http://localhost:8000/producers/awards/intervals' \
	-H 'accept: application/json'
```

## Estrutura do projeto

A aplicação segue **Clean Architecture** com as seguintes camadas:

- **src/domain/**: Entidades e contratos de repositório (camada mais interna, sem dependências externas)
- **src/repository/**: Implementações de repositório com SQLAlchemy + SQLite em memória
- **src/business/**: Serviços e use cases (lógica de negócio)
- **src/rest/**: Controladores, schemas e rotas HTTP
- **src/core/**: Configuração, container de DI e exceções

## Decisões técnicas

- **FastAPI**: Framework web por validação automática de schemas e suporte a tipagem
- **SQLAlchemy + SQLite in-memory**: Banco embarcado sem dependências externas
- **dependency-injector**: Injeção de dependência para todas as camadas
- **pydantic-settings**: Configuração via variáveis de ambiente
- **pytest**: Framework de testes com apenas testes de integração
- **Richardson Level 2**: API RESTful com recursos identificados por URI
