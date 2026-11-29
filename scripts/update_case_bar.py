# scripts/update_case_bar.py - substitui o case do bar pelo version rico do README
import pathlib
import yaml

p = pathlib.Path("content/projects.yaml")
data = yaml.safe_load(p.read_text(encoding="utf-8"))

case = {
    "id": "sistema-gestao-bar",
    "nome": "Sistema de Gestao para Bares",
    "tagline": "Sistema web local-first para bar: mesas, comandas, caixa, estoque e relatorios - PC caixa + tablet Android, sem internet",
    "status": "Em producao",
    "destaque": True,
    "contexto": (
        "Bar operava com caderno de comandas, calculo manual de conta e estoque no papel. "
        "Internet nao confiavel, tablets Android reaproveitados e equipe com pouca familiaridade "
        "com tecnologia. Precisava operar 100% na rede local, por toque em tela pequena, "
        "com plano B de operacao so pelo PC se o Wi-Fi cair."
    ),
    "decisao": (
        "Flask + Waitress num PC Windows (caixa), clientes Chrome na rede local. SQLite em WAL "
        "para concorrencia tablet+PC na mesma comanda sem perda nem duplicidade. Login por PIN "
        "com perfis Operador/Gerente e autorizacao do gerente em acoes sensiveis, com trilha de "
        "quem/quando. Caixa com conferencia por forma de pagamento e regra de negocio 'noite do "
        "caixa' (pos-meia-noite conta no dia da abertura). Frontend responsivo a partir de 360px "
        "com PWA instalavel. PyInstaller gera .exe standalone com janela Tkinter do servidor; "
        "instalacao via .bat configura firewall e inicio com Windows. Backup automatico com "
        "retencao de 7. Versao desktop Tkinter preservada em tag v1.0-tkinter."
    ),
    "stack": [
        "Python 3.14", "Flask + Waitress", "SQLite (WAL)",
        "Jinja2 + CSS proprio + JS vanilla", "PyInstaller (.exe standalone)",
        "PWA / Service Workers", "pytest", "PowerShell (instalacao e firewall)",
    ],
    "impacto": [
        "Tablet e PC operam a mesma comanda simultaneamente, sem perda nem duplicidade",
        "100% rede local: sem internet; plano B opera o bar inteiro so pelo PC",
        "Acoes sensiveis exigem PIN de gerente na hora + trilha de auditoria",
        "Caixa conferido por forma de pagamento (dinheiro, debito, credito, PIX)",
        "Cardapio importado de planilha com preview linha a linha e erros destacados",
        "Relatorios com regra 'noite do caixa' e exportacao CSV",
        "Backup automatico (7 retencao) + backup manual sob demanda",
        ".exe instala sem Python e inicia com o Windows",
        "Layout a partir de 360px: celular, tablet e PC",
        "11 etapas documentadas + roteiro de instalacao e treinamento da equipe",
    ],
}

for i, proj in enumerate(data["projetos"]):
    if proj.get("id") == "sistema-gestao-bar":
        data["projetos"][i] = case
        break
else:
    raise SystemExit("ERRO: case sistema-gestao-bar nao encontrado")

p.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
print("Case do bar atualizado: Sistema de Gestao para Bares (cliente anonimizado).")
