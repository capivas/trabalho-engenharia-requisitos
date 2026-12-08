# Documentação de Requisitos – Sistema de Agendamento de Atendimentos

Trabalho de Complementação da disciplina de **Engenharia de Requisitos** – Análise e Desenvolvimento de Sistemas, UniEVANGÉLICA.

- **Aluno:** Victor Hugo Ferreira Camargo
- **Professora:** Natasha Sophie Pereira
- **Ano:** 2026

Documentação de requisitos de um sistema web de agendamento de atendimentos para uma clínica multiprofissional **fictícia**, considerando pacientes, atendentes e administradores. As entrevistas e as sessões de validação são **simuladas**, criadas para fins acadêmicos.

## Conteúdo do repositório

| Caminho | Conteúdo |
|---|---|
| `docs/relatorio/relatorio.pdf` | Relatório técnico completo (ABNT) |
| `requisitos/` | Requisitos no StrictDoc: necessidades, requisitos (F, NF, RN) e histórias de usuário |
| `strictdoc_config.py` | Configuração do projeto no StrictDoc |
| `export/html/` | Exportação em HTML (abra `index.html`); matriz completa em `traceability_matrix.html` |
| `planilhas/backlog.ods` | Backlog priorizado (editável) |
| `planilhas/matriz-rastreabilidade.ods` | Matriz de rastreabilidade (editável) |
| `planilhas/registro-mudancas.ods` | Registro da mudança SM-01 e histórico de versões (editável) |
| `docs/evidencias/` | Capturas de tela da ferramenta (descritas no README da pasta) |

## Versões dos artefatos

| Tag | Descrição |
|---|---|
| `v1.0` | Linha de base: 12 necessidades, 12 F, 6 NF, 5 RN, 12 histórias |
| `v1.1` | Correções da revisão (DEF-01 a DEF-08) e padronização US → HU |
| `v2.0` | Mudança SM-01: lista de espera (NC-13, F-13, F-14, RN-06, HU-13) |

## Ferramentas utilizadas

- [StrictDoc](https://strictdoc.readthedocs.io) 0.32.2 (Python 3.11): gestão de requisitos e rastreabilidade
- Git e GitHub: versionamento
- LibreOffice Writer e Calc: relatório e planilhas
- Visual Studio Code: edição dos arquivos de requisitos

## Como visualizar os requisitos

```bash
pip install strictdoc==0.32.2
strictdoc server .
```

Depois, acesse `http://127.0.0.1:5111`. Para comparar versões, use a tela **Diff**, por exemplo:
`http://127.0.0.1:5111/diff?left_revision=v1.0&right_revision=v1.1&tab=diff`

Sem instalar nada, também é possível abrir `export/html/index.html` no navegador.