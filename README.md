# Lista de Presentes - Chá de Casa Nova

Este é um projeto FastAPI para gerenciar uma lista de presentes para chá de casa nova, totalmente responsivo para mobile.

## 📱 Características

- ✅ **Totalmente responsivo** para mobile, tablet e desktop
- ✅ **PWA (Progressive Web App)** - pode ser instalado como app
- ✅ **Interface moderna** com design elegante
- ✅ **Otimizado para touch** em dispositivos móveis
- ✅ **Cache inteligente** para melhor performance

## 🐍 Requisitos do Sistema

- **Python 3.11+** (recomendado)
- **Windows 10/11** ou **Linux/macOS**
- **Navegador moderno** (Chrome, Firefox, Safari, Edge)

## 🚀 Instalação e Execução

### Opção 1: Scripts automáticos (Recomendado)

1. **Instalar Python 3.11**:
   - Baixe do site oficial: https://www.python.org/downloads/
   - **IMPORTANTE**: Marque "Add Python to PATH" durante a instalação
   - Verifique a instalação: `python --version`

2. **Execute o script de instalação**:
   ```cmd
   install.bat
   ```

3. **Execute o projeto**:
   ```cmd
   run.bat
   ```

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

1. **Instale as dependências**:
```cmd
python -m pip install -r requirements.txt
```

2. **Inicialize os dados**:
```cmd
python -m app.seed_data
```

3. **Execute o servidor**:
```cmd
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4. **Acesse**: http://localhost:8000

## Estrutura do Projeto

- `app/main.py`: Aplicação principal FastAPI
- `app/models/gift.py`: Modelo de dados para presentes
- `app/schemas/gift_schema.py`: Schemas Pydantic
- `app/repository/gift_repository.py`: Camada de acesso a dados
- `app/services/gift_services.py`: Lógica de negócio
- `app/routers/gift_routers.py`: Rotas da API
- `app/templates/index.html`: Template HTML
- `app/static/images/`: Imagens dos presentes

## 🎯 Funcionalidades

### 📱 **Interface Responsiva**
- **Grid adaptativo** que se ajusta a qualquer tamanho de tela
- **Touch-friendly** - botões e elementos otimizados para mobile
- **Popup inteligente** com animações suaves
- **Navegação intuitiva** com botão "Voltar" responsivo

### 🎁 **Gestão de Presentes**
- **Listar presentes** disponíveis por categoria
- **Escolher presentes** com nome da pessoa
- **Interface visual** moderna e elegante
- **Validação de formulários** com feedback visual

### 🚀 **PWA (Progressive Web App)**
- **Instalável** como app nativo
- **Funciona offline** com cache inteligente
- **Service Worker** para melhor performance
- **Manifest** configurado para instalação

### 📊 **Tecnologias Utilizadas**
- **FastAPI 0.115.6** - Framework web moderno
- **SQLAlchemy 2.0.36** - ORM para banco de dados
- **Jinja2 3.1.4** - Templates HTML
- **Uvicorn 0.32.1** - Servidor ASGI
- **Python 3.11+** - Linguagem de programação

