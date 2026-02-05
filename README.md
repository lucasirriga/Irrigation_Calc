# Irrigation Calc - Plugin QGIS

Plugin para cálculos de irrigação e dimensionamento hidráulico no QGIS.

## Estrutura do Projeto

- `irrigation_calc.py`: Lógica principal e menu.
- `resources.qrc`: Definição de recursos (ícones).
- `deploy/`: Scripts de automação.
- `metadata.txt`: Configurações e versão.

## Como Usar o Sistema de Deploy Automatizado

O sistema foi configurado para facilitar a atualização de versões via GitHub.

### Pré-requisitos

1. Python instalado e no PATH do sistema.
2. Git instalado e configurado.
3. Repositório GitHub criado e remoto configurado.

### Passos para criar uma nova versão

1. Faça as alterações no código.
2. Execute o arquivo `deploy.bat` (duplo clique ou via CMD).

**O script fará automaticamente:**

1. Incrementará a versão no `metadata.txt` (ex: 0.1 -> 0.2).
2. Criará um ZIP na pasta `dist/`.
3. Calculará o MD5 do arquivo.
4. Atualizará (ou criará) o arquivo `plugins.xml` com a nova versão e hash.
5. Executará `git add`, `git commit` e `git push` para enviar ao GitHub.

### Configuração Inicial (Primeira Vez)

1. Edite `deploy/update_version.py` e altere a variável `repo_url` (linha 108 aprox) para a URL direta do seu ZIP no GitHub (ex: `https://github.com/SEU_USUARIO/SEU_REPO/raw/main/dist/Irrigation_Calc.zip`).
2. No QGIS, adicione um novo Repositório de Plugins apontando para a URL "Raw" do arquivo `plugins.xml` no seu GitHub (ex: `https://raw.githubusercontent.com/SEU_USUARIO/SEU_REPO/main/plugins.xml`).

## Compilação de Recursos

Se alterar o ícone (`icon.svg`), você pode precisar recompilar o arquivo de recursos se estiver usando o `resources.py` (neste exemplo simplificado, estamos carregando via path direto em alguns casos, mas o padrão é usar `pyrcc5`).
Comando: `pyrcc5 -o resources.py resources.qrc`
