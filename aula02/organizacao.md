# Organização do repositório

## Raiz antes do git init
Saída de git rev-parse --show-toplevel:
A saída de `git rev-parse --show-toplevel` antes do `git init` ficou sem registro. Antes da inicialização, uma tentativa de `git commit` na pasta `Desktop\uc9` retornou `fatal: not a git repository (or any of the parent directories): .git`.

## Estrutura criada

```text
uc9/
├── .gitignore
├── README.md
├── aula01/
│   ├── ambiente.md
│   ├── backlog.md
│   ├── diagnostico.py
│   └── test_diagnostico.py
└── aula02/
    ├── dados-recebidos.csv
    ├── organizacao.md
    ├── privacidade.py
    ├── requisitos.md
    └── test_privacidade.py
```

## .gitignore

| Linha | Por que não entra no histórico |
|---|---|
| `__pycache__/`, `*.py[cod]`, `*$py.class` | São arquivos compilados ou de cache gerados pelo Python. |
| `env/`, `venv/`, `ENV/` | São pastas de ambientes virtuais que podem ser recriadas em cada computador. |
| `build/`, `dist/`, `*.egg-info/`, `*.egg` | São arquivos e pastas gerados na compilação ou no empacotamento. |
| `*.log`, `*.tmp`, `*.bak`, `*.swp` | São logs, temporários e cópias locais gerados durante o trabalho. |
| `DS_Store`, `Thumbs.db` | São padrões do arquivo para metadados do sistema. No macOS, o nome usual é `.DS_Store`, com ponto inicial. |
| `idea/`, `vscode/` | São padrões do arquivo para pastas de configuração local da IDE. As pastas usuais são `.idea/` e `.vscode/`. |
| `*.tcl`, `*.tk` | O arquivo ignora essas extensões como possíveis temporários do Tkinter. Se o projeto usar código-fonte Tcl/Tk, esses padrões precisam ser revistos. |

As entradas repetidas `env/` e `venv/` aparecem uma vez na tabela.

## Depois do git init
Saída de git status --short:
Saída atual de `git status --short` na cópia extraída do ZIP, antes de atualizar este documento. A saída imediatamente após o `git init` ficou sem registro.

```text
 M .gitignore
 M README.md
 m aula01
 M aula02/organizacao.md
 M aula02/privacidade.py
 M aula02/requisitos.md
 M aula02/test_privacidade.py
```

## Pendências (Git ausente, permissão, etc.)

- A pasta `aula01/` tem seu próprio repositório Git. O repositório da UC9 registra a pasta como referência ao repositório interno. Se os arquivos da Aula 1 precisarem aparecer individualmente no repositório da UC9, essa organização ainda precisa ser ajustada.
- O `.gitignore` do ZIP ainda não inclui quatro entradas propostas na Aula 2: `.venv/`, `*.db`, `.env` e `dados-reais/`.
