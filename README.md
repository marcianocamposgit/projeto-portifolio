# Portfolio Engine

Gerador de site estatico (SSG) customizado para portfolio de engenharia de software.

Conteudo e apresentacao separados: dados em YAML, templates em Jinja2, saida em HTML estatico.

## Principios

- **SSOT**: Todo conteudo vive em `content/*.yaml`. O HTML nunca e editado manualmente.
- **Fail-fast**: Validacao de schema antes do build. YAML invalido = build abortado.
- **Zero framework CSS**: Design system proprio, responsivo, com suporte a impressao.
- **Adicionar um case novo**: Editar `content/projects.yaml`, rodar `python site_builder.py`.

## Como rodar

```bash
git clone https://github.com/marcianocamposgit/projeto-portifolio.git
cd projeto-portifolio

python -m venv venv
.\venv\Scripts\Activate.ps1    # Windows
pip install -r requirements.txt

# Validar conteudo
python schema_validator.py

# Gerar site
python site_builder.py

# Abrir no navegador
start public\index.html        # Windows
```

## Estrutura

```
projeto-portifolio/
├── content/
│   ├── profile.yaml           # Dados pessoais, competencias
│   └── projects.yaml          # Cases (contexto, decisao, stack, impacto)
├── templates/
│   ├── index.html             # Template Jinja2
│   └── base.css               # Design system
├── public/                    # Gerado (gitignore)
│   ├── index.html
│   └── style.css
├── site_builder.py            # Build engine
├── schema_validator.py        # Validacao fail-fast
├── requirements.txt
└── README.md
```

## Adicionar novo projeto

1. Editar `content/projects.yaml`
2. Seguir o formato: id, nome, tagline, contexto, decisao, stack, impacto
3. Rodar `python site_builder.py`
4. Pronto

## Stack do builder

- Python 3.12
- Jinja2 (templates)
- PyYAML (dados)
- CSS puro (design system)
