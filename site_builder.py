"""
Portfolio Site Builder — SSG minimo.
Le YAML (SSOT), valida schema, renderiza Jinja2, gera HTML em public/.
"""

import sys
import shutil
from pathlib import Path
import yaml
from jinja2 import Environment, FileSystemLoader

from schema_validator import validate


BASE_DIR = Path(__file__).parent
CONTENT_DIR = BASE_DIR / "content"
TEMPLATES_DIR = BASE_DIR / "templates"
PUBLIC_DIR = BASE_DIR / "public"


def load_yaml(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def build():
    print("=" * 50)
    print("  Portfolio Builder")
    print("=" * 50)

    # 1. Validar
    print("\n[1/4] Validando schemas...")
    if not validate(CONTENT_DIR):
        print("\nBuild abortado: corrija os erros acima.")
        return 1

    # 2. Carregar dados
    print("[2/4] Carregando conteudo...")
    profile = load_yaml(CONTENT_DIR / "profile.yaml")
    projects = load_yaml(CONTENT_DIR / "projects.yaml")

    destaques = [p for p in projects["projetos"] if p.get("destaque")]
    outros = [p for p in projects["projetos"] if not p.get("destaque")]

    print(f"       Perfil: {profile['nome']}")
    print(f"       Projetos: {len(projects['projetos'])} ({len(destaques)} destaque)")

    # 3. Renderizar
    print("[3/4] Renderizando template...")
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=True,
    )
    template = env.get_template("index.html")

    html = template.render(
        profile=profile,
        projetos_destaque=destaques,
        projetos_outros=outros,
        todos_projetos=projects["projetos"],
    )

    # 4. Gerar saida
    print("[4/4] Gerando public/...")
    PUBLIC_DIR.mkdir(exist_ok=True)

    # Copiar CSS
    css_src = TEMPLATES_DIR / "base.css"
    if css_src.exists():
        shutil.copy2(css_src, PUBLIC_DIR / "style.css")

    # Escrever HTML
    output = PUBLIC_DIR / "index.html"
    with open(output, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\nBuild concluido: {output}")
    print(f"Abra no navegador: file:///{output.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(build())
