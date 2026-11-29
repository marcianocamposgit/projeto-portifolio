# scripts/publish.ps1 - valida, builda, publica em docs/ e push
param([string]$Message = "chore: rebuild portfolio")
$ErrorActionPreference = "Stop"
$py = ".\venv\Scripts\python.exe"

& $py schema_validator.py
& $py site_builder.py

# Artefato publicado em docs/ (Pages serve /docs); public/ = preview local
New-Item -ItemType Directory -Path docs -Force | Out-Null
Copy-Item public\* docs\ -Recurse -Force
if (-not (Select-String -Path .gitignore -Pattern '^public/$' -Quiet)) {
    Add-Content .gitignore "`npublic/"
}
git rm -r --cached public --quiet 2>$null

git add -A
$staged = git diff --cached --name-only
if ($staged) {
    git commit -m $Message
    git push
    Write-Host "Publicado em docs/. Falta: repo publico + Pages em main /docs" -ForegroundColor Green
} else {
    Write-Host "Nada novo para publicar." -ForegroundColor Yellow
}
