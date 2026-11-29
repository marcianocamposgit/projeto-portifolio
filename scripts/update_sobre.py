# scripts/update_sobre.py - Sobre trajetoria (3 paragrafos) + titulo identidade, pt-BR com acentos
import pathlib
import yaml

p = pathlib.Path("content/profile.yaml")
d = yaml.safe_load(p.read_text(encoding="utf-8"))

d["titulo"] = (
    "Analista de Engenharia de Testes & Desenvolvedor de Software | "
    "C# .NET & Python | Chão de Fábrica ao Código em Produção"
)

d["sobre"] = (
    "Mais de 15 anos trabalhando com tecnologia em ambientes industriais. "
    "Comecei na eletrônica e no suporte técnico, passei por automação, "
    "engenharia de testes em fábricas de notebooks e SSDs, e hoje desenvolvo "
    "as ferramentas que faltam no processo.\n\n"
    "Trabalho com C# .NET, Python, PowerShell e JavaScript. Minha base em "
    "eletrônica, firmware, integração SAP/MES e rastreabilidade me permite "
    "entender o problema de quem opera e construir a solução como quem "
    "desenvolve. Meus projetos sempre começam sentando com o usuário, "
    "entendendo a dor no detalhe — além da análise de processos — e terminam "
    "com software funcionando na mão de quem precisa: documentado e com "
    "treinamento entregue.\n\n"
    "Formação técnica em Programação e Automação Industrial e Gestão de TI, "
    "com pós-graduações em Engenharia de Software, IoT, Desenvolvimento "
    "Mobile e Engenharia Eletrônica. Certificações Google Android Enterprise."
)

p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=100), encoding="utf-8")
print("Sobre + titulo atualizados: 3 paragrafos, pt-BR com acentos.")
