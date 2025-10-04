# Lista de Presentes - Chá de Casa Nova

Este é um projeto FastAPI para gerenciar uma lista de presentes para chá de casa nova.

## Problemas Identificados e Soluções

### 1. Dependências não instaladas
**Problema**: As dependências do Python não estão instaladas no sistema.

**Solução**: 
1. Instale o Python 3.8+ no seu sistema
2. Execute: `pip install -r requirements.txt`

### 2. Erros de Linter no HTML
**Problema**: O linter está interpretando templates Jinja2 como JavaScript.

**Solução**: 
- Os erros na linha 23 do `index.html` são falsos positivos
- O código está correto para templates Jinja2
- Configurei o VS Code para reconhecer templates Jinja2

### 3. Imports corrigidos
**Problema**: Alguns imports estavam incorretos.

**Soluções aplicadas**:
- Corrigido `app.repositories` para `app.repository` em `gift_services.py`
- Corrigido `gift_router` para `gift_routers` em `main.py`

## Como executar o projeto

### Opção 1: Scripts automáticos (Recomendado)

1. **Instalar Python** (se ainda não tiver):
   - Baixe do site oficial: https://www.python.org/downloads/
   - **IMPORTANTE**: Marque "Add Python to PATH" durante a instalação

2. **Execute o script de instalação**:
   ```cmd
   install.bat
   ```

3. **Execute o projeto**:
   ```cmd
   run.bat
   ```

### Opção 2: Comandos manuais

1. Instale as dependências:
```cmd
python -m pip install -r requirements.txt
```

2. Execute o servidor:
```cmd
uvicorn app.main:app --reload
```

3. Acesse: http://localhost:8000

## Estrutura do Projeto

- `app/main.py`: Aplicação principal FastAPI
- `app/models/gift.py`: Modelo de dados para presentes
- `app/schemas/gift_schema.py`: Schemas Pydantic
- `app/repository/gift_repository.py`: Camada de acesso a dados
- `app/services/gift_services.py`: Lógica de negócio
- `app/routers/gift_routers.py`: Rotas da API
- `app/templates/index.html`: Template HTML
- `app/static/images/`: Imagens dos presentes

## Funcionalidades

- Listar presentes disponíveis
- Escolher presentes (com nome da pessoa)
- Interface web simples e responsiva

