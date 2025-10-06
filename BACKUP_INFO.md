# Sistema de Backup Automático - Lista de Presentes

## 🛡️ Proteção Contra Perda de Dados

Este sistema foi criado para resolver o problema de perda de dados quando o servidor é reiniciado.

## 📁 Como Funciona

### Backup Automático
- **Quando**: Sempre que alguém escolhe um presente
- **Onde**: Arquivos CSV na pasta raiz do projeto
- **Arquivos criados**:
  - `gifts_backup.csv` - Lista de todos os presentes
  - `categories_backup.csv` - Lista de todas as categorias

### Restauração Automática
- **Quando**: Sempre que o servidor é iniciado
- **Condição**: Se os arquivos CSV existirem
- **Resultado**: Dados são restaurados automaticamente

## 🔧 Scripts Manuais

### Backup Manual
```bash
python backup_manual.py
```
- Faz backup manual de todos os dados
- Útil para backup antes de mudanças importantes

### Restauração Manual
```bash
python restore_manual.py
```
- Restaura dados do CSV para o banco
- ⚠️ **CUIDADO**: Substitui todos os dados atuais

## 📊 Estrutura dos Arquivos CSV

### gifts_backup.csv
```csv
id,name,image,chosen_by,is_chosen,category_id
1,"Panela de Pressão","panela.jpg","Maria Silva",True,1
2,"Jogo de Pratos","pratos.jpg","",False,1
```

### categories_backup.csv
```csv
id,name,description
1,"Cozinha","Utensílios para cozinha"
2,"Quarto","Itens para o quarto"
```

## 🚀 Vantagens da Solução

1. **Simplicidade**: Usa apenas CSV, sem dependências extras
2. **Automático**: Não precisa lembrar de fazer backup
3. **Rápido**: Backup instantâneo a cada escolha
4. **Confiável**: Dados sempre preservados
5. **Portável**: Arquivos CSV podem ser copiados facilmente

## 🔍 Verificação

Para verificar se o backup está funcionando:

1. Escolha um presente na lista
2. Verifique se os arquivos `gifts_backup.csv` e `categories_backup.csv` foram criados
3. Reinicie o servidor
4. Verifique se o presente escolhido não aparece mais na lista

## 🆘 Em Caso de Problemas

1. **Dados não são salvos**: Verifique se há erros no console
2. **Arquivos CSV não existem**: Execute `python backup_manual.py`
3. **Dados não são restaurados**: Execute `python restore_manual.py`

## 📝 Logs

O sistema registra todas as operações no console:
- ✅ "Backup realizado com sucesso"
- ✅ "Restauração realizada com sucesso"
- ❌ "Erro ao fazer backup" (se houver problemas)
