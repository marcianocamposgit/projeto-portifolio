"""
Validador fail-fast dos YAMLs de conteudo.
Garante que profile.yaml e projects.yaml estao no formato esperado
antes do build gerar HTML quebrado.
"""

import sys
from pathlib import Path
import yaml


REQUIRED_PROFILE_FIELDS = ["nome", "titulo", "sobre", "links", "competencias"]
REQUIRED_PROFILE_LINKS = ["github"]
REQUIRED_PROJECT_FIELDS = ["id", "nome", "tagline", "status", "repo", "contexto", "decisao", "stack", "impacto"]


def validate_profile(data: dict) -> list:
    errors = []
    for field in REQUIRED_PROFILE_FIELDS:
        if field not in data or not data[field]:
            errors.append(f"[profile] Campo obrigatorio ausente: '{field}'")

    if "links" in data:
        for link in REQUIRED_PROFILE_LINKS:
            if link not in data["links"] or not data["links"][link]:
                errors.append(f"[profile] Link obrigatorio ausente: '{link}'")

    return errors


def validate_projects(data: dict) -> list:
    errors = []
    if "projetos" not in data or not isinstance(data["projetos"], list):
        return ["[projects] Chave 'projetos' ausente ou nao e uma lista"]

    ids_vistos = set()
    for i, proj in enumerate(data["projetos"]):
        prefix = f"[projects][{i}]"

        for field in REQUIRED_PROJECT_FIELDS:
            if field not in proj or not proj[field]:
                errors.append(f"{prefix} Campo obrigatorio ausente: '{field}'")

        proj_id = proj.get("id", "")
        if proj_id in ids_vistos:
            errors.append(f"{prefix} ID duplicado: '{proj_id}'")
        ids_vistos.add(proj_id)

        if "stack" in proj and not isinstance(proj["stack"], list):
            errors.append(f"{prefix} 'stack' deve ser uma lista")

        if "impacto" in proj and not isinstance(proj["impacto"], list):
            errors.append(f"{prefix} 'impacto' deve ser uma lista")

    return errors


def validate(content_dir: Path) -> bool:
    """Valida todos os YAMLs. Retorna True se ok, False se tem erros."""
    all_errors = []

    profile_path = content_dir / "profile.yaml"
    projects_path = content_dir / "projects.yaml"

    if not profile_path.exists():
        all_errors.append(f"Arquivo nao encontrado: {profile_path}")
    else:
        with open(profile_path, "r", encoding="utf-8") as f:
            profile = yaml.safe_load(f)
        all_errors.extend(validate_profile(profile))

    if not projects_path.exists():
        all_errors.append(f"Arquivo nao encontrado: {projects_path}")
    else:
        with open(projects_path, "r", encoding="utf-8") as f:
            projects = yaml.safe_load(f)
        all_errors.extend(validate_projects(projects))

    if all_errors:
        print("VALIDACAO FALHOU:")
        for err in all_errors:
            print(f"  x {err}")
        return False

    print(f"Validacao OK: profile ({profile_path.name}) + projects ({projects_path.name})")
    return True


if __name__ == "__main__":
    content_dir = Path(__file__).parent / "content"
    success = validate(content_dir)
    sys.exit(0 if success else 1)
