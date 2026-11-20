# Análise de Sentimentos e Emoções em Linguagem Natural Relacionada ao TDAH — Revisão Sistemática da Literatura (PRISMA 2020 / PRISMA-S)

[![PRISMA 2020](https://img.shields.io/badge/PRISMA-2020%20%2F%20PRISMA--S-1F4E79)](protocolo/checklist_prisma_2020_prisma_s.md)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B%20(Stdlib)-3776AB)](gerar_resultados.py)
[![License: MIT + CC-BY 4.0](https://img.shields.io/badge/License-MIT%20%2F%20CC--BY%204.0-2E7D32)](LICENSE)
[![PPGCC / UEL](https://img.shields.io/badge/Mestrado-PPGCC%20%2F%20UEL-8B0000)](manuscrito/rsl_tdah_analise_sentimentos.pdf)

Repositório oficial de reprodutibilidade, dados auditáveis e instrumentos de validação independente da Revisão Sistemática da Literatura (RSL) conduzida no **Programa de Pós-Graduação em Ciência da Computação (PPGCC)** da **Universidade Estadual de Londrina (UEL)**.

- **Autor:** Pedro Lucas Praxedes Bonifácio Fernandes (`pedro.bonifacio.fernandes@uel.br`)
- **Diretrizes Metodológicas:** Kitchenham & Charters (2007), PRISMA 2020 (Page et al., 2021), PRISMA-S (Rethlefsen et al., 2021) e *Snowballing* Bidirecional em 3 iterações (Wohlin, 2014).
- **Versão do Protocolo:** `v5` congelada em 20 de novembro de 2026.

---

## Principais Resultados Auditados

| Indicador PRISMA 2020 / Síntese | Resultado Verificado |
|---|---|
| **Via 1 — Bases indexadas (9 buscas concluídas; 5 com expansão afetiva)** | `340` brutos → `44` filtros automáticos → `98` duplicatas (`CE1`) → **`198` únicos** |
| **Via 2 — *Snowballing* (3 iterações via OpenAlex)** | `1.637` vínculos de citação (`1.522` obras únicas) → **`7` exclusivos** |
| **Triagem unificada (Etapa 1 — Título e Resumo)** | **`205` registros únicos** → `164` excluídos → **`41` buscados para texto integral** |
| **Recuperação e Elegibilidade (Etapa 2 — Texto Integral)** | `1` não recuperado (`E046`, LNNS 1839 fechado) → **`40` avaliados** → `16` excluídos → **`24` estudos primários** |
| **Distribuição Temporal e Idiomas (`n = 24`)** | `2015–2026` (**`83,3%` entre `2023–2026`**) em **8 idiomas**; **`0` estudos computacionais em português** |
| **Rubrica Própria de Completude de Relato (`Q1`–`Q6`)** | Soma `130,5 / 144,0` \| Média **`5,44 / 6,0`** \| Mediana **`5,50`** |
| **Risco de Viés Determinístico (`D1`–`D5`)** | **`6` Baixo (`25,0%`)** \| **`15` Moderado (`62,5%`)** \| **`3` Alto (`12,5%`)** |
| **Análise de Sensibilidade (`N = 24` → `N = 21` sem Risco Alto)** | Conclusões centrais 100% preservadas; corpora sem filtro de voz caem de `16,7%` para `4,8%` |

---

## Estrutura Organizada do Repositório

```text
rsl-tdah-analise-sentimentos/
├── README.md                                        # Documentação principal e guia de reprodutibilidade
├── LICENSE                                          # Licença dupla: MIT (código) + CC-BY 4.0 (metadados/tabelas)
├── requirements.txt                                 # Zero dependências externas para auditoria determinística
├── gerar_resultados.py                              # Auditoria determinística PRISMA, risco de viés e sensibilidade
├── calcular_kappa_orientador.py                     # Cálculo de Po (Wilson 95%) e Kappa de Cohen (Fleiss 95%)
│
├── manuscrito/                                      # Manuscritos completos em LaTeX e PDF (formato SBC)
│   ├── rsl_tdah_analise_sentimentos.pdf             # Versão Integral da Dissertação (27 páginas — PPGCC/UEL)
│   ├── rsl_tdah_analise_sentimentos.tex             # Código-fonte LaTeX da versão integral (com Apêndice A)
│   ├── rsl_tdah_submissao_sbc_12p_anonimo.pdf       # Versão Enxuta Duplo-Cega para Submissão SBC (11 páginas)
│   ├── rsl_tdah_submissao_sbc_12p_anonimo.tex       # Código-fonte LaTeX da versão duplo-cega
│   └── sbc-template.sty                             # Estilo tipográfico oficial da SBC
│
├── protocolo/                                       # Rastreabilidade metodológica PRISMA 2020 e PRISMA-S
│   ├── checklist_prisma_2020_prisma_s.md            # Checklist PRISMA 2020 (27 itens) e PRISMA-S (16 itens)
│   ├── roteiro_conducao_rsl.md                      # Histórico cronológico v1–v5 (prospectivo vs. retrospectivo)
│   └── apendice_strings_literais_prisma_s.txt       # Strings de busca 100% literais por base e verificações BR
│
├── dados/                                           # Planilhas auditáveis de busca, seleção, extração e viés
│   ├── rsl_tdah_buscas.csv                          # Log de datas, interfaces, strings, filtros e contingências
│   ├── rsl_tdah_registros.csv                       # Base consolidada dos 205 registros únicos (E001–E205)
│   ├── rsl_tdah_triagem.csv                         # Decisões de Etapa 1, recuperação (E046) e exclusões Etapa 2
│   ├── rsl_tdah_proveniencia_unificada.csv          # Unicidade aritmética Via 1 (198) + Via 2 (7) = 205
│   ├── rsl_tdah_extracao.csv                        # Matriz de 26 campos dos 24 estudos (voz, sobreposição, páginas)
│   ├── rsl_tdah_snowballing_log.csv                 # Log das 3 iterações de citações (1.637 vínculos; 1.522 únicos)
│   ├── avaliacao_risco_de_vies.csv                  # Matriz D1–D5, omissões (NR=M) e risco global determinístico
│   └── exports/                                     # Exportações brutas de metadados das bases indexadas
│
├── auditoria_revisor2/                              # Kit cego para validação independente interavaliadores
│   ├── Kit_Revisor2_Validacao_Independente.xlsx     # Planilha Excel interativa (5 abas cegas + fórmula ao vivo)
│   ├── Manual_Revisor2_Validacao_Independente.docx  # Guia prático de preenchimento para o Revisor 2
│   ├── Manual_Revisor2_Validacao_Independente.md    # Versão Markdown do manual do Revisor 2
│   ├── INDICE_CEGO_ACESSO_40_TEXTOS_COMPLETOS.md    # Links DOI diretos em ordem de ID (sem revelar decisão R1)
│   ├── rsl_tdah_amostra_kappa.csv                   # Amostra cega estratificada da Etapa 1 (n = 51)
│   ├── rsl_tdah_auditoria_etapa2_extracao.csv       # Amostra cega rápida da Etapa 2 (n = 10)
│   ├── rsl_tdah_auditoria_40_textos_completos.csv   # Auditoria cega integral dos 40 textos completos (n = 40)
│   └── rsl_tdah_auditoria_24_extracao_vies.csv      # Conferência cega da extração e viés D1–D5 (n = 24)
│
└── material_complementar/                           # Apresentações, sínteses e pacotes ZIP congelados
    ├── Apresentacao_Slides_RSL_Orientador.pptx      # Slides executivos de defesa/orientação
    ├── Apresentacao_Orientador_RSL_v5_24Estudos.docx# Relatório executivo para reunião de orientação
    ├── Resumos_24_Estudos_RSL_TDAH.docx             # Fichamento individual detalhado dos 24 estudos primários
    ├── Proposta_Artigo_Dissertacao_TDAH.docx        # Delineamento experimental derivado (à prova de circularidade)
    ├── Plano_Fechamento_Orientacao_e_Submissao.docx # Comparativo estratégico de eventos/periódicos e checklist
    ├── Pacote_Reprodutibilidade_RSL_TDAH_v5.zip     # Pacote congelado completo (identificado)
    └── Pacote_Suplementar_Anonimo_DoubleBlind.zip   # Pacote congelado 100% anônimo para revisão duplo-cega
```

---

## Reprodução Determinística em 1 Comando

Os scripts principais utilizam **exclusivamente a biblioteca padrão do Python ($\ge 3.10$)** e detectam automaticamente a pasta `dados/` e `auditoria_revisor2/`:

```bash
# 1. Auditar unicidade de DOIs/títulos, fluxo PRISMA 2020, regra formal de viés (6/15/3),
#    coerência estrita de omissões (NR = Moderado) e análise de sensibilidade (N=24 vs. N=21):
python gerar_resultados.py

# 2. Verificar status das planilhas cegas (ou calcular Po, Kappa de Cohen com IC 95% e
#    gerar trecho LaTeX automático assim que Kit_Revisor2_Validacao_Independente.xlsx for salvo):
python calcular_kappa_orientador.py
```

---

## Regra Determinística de Risco de Viés (`D1`–`D5`)

Instrumento próprio de avaliação crítica (distinto da rubrica de completude de relato `Q1`–`Q6` e distinto da grade formal do MMAT):
- **Regra estrita de relato insuficiente (`NR`):** ausência de relato sem falha demonstrada (ex.: *split* por autor não explicitado ou código não publicado em estudo de plataforma única) recebe **sempre `Moderado` (`M`)** em `dominios_relato_insuficiente`, **nunca `Alto` (`A`) automático** (propriedade verificada por asserção em `gerar_resultados.py`).
- **Regra Global Determinística:** sobre o conjunto $\mathcal{A}$ de domínios aplicáveis ($\neq \text{NA}$):
  1. **`Alto (A)`** se $\mathrm{cont}(\text{A}) \ge 2$;
  2. **`Baixo (B)`** se $\mathrm{cont}(\text{A}) = 0$, $\text{D4} = \text{B}$ e $\mathrm{cont}(\text{B}) / |\mathcal{A}| \ge 0{,}50$;
  3. **`Moderado (M)`** nos demais casos.

---

## Como Citar

```bibtex
@techreport{fernandes2026rsltdah,
  author      = {Fernandes, Pedro Lucas Praxedes Bonif{\'a}cio},
  title       = {Revis{\~a}o Sistem{\'a}tica da Literatura sobre An{\'a}lise de Sentimentos e Emo{\c{c}}{\~o}es em Linguagem Natural Relacionada ao {TDAH}},
  institution = {Programa de P{\'o}s-Gradua{\c{c}}{\~a}o em Ci{\^e}ncia da Computa{\c{c}}{\~a}o, Universidade Estadual de Londrina (UEL)},
  year        = {2026},
  url         = {https://github.com/pedropraxedes03/rsl-tdah-analise-sentimentos}
}
```

## Licença e Ética de Dados

- **Código e scripts (`.py`, `.tex`, `.sty`):** [MIT License](LICENSE).
- **Metadados bibliográficos, matrizes de extração, logs de citação e documentação (`.csv`, `.xlsx`, `.md`, `.docx`, `.pptx`):** [CC-BY 4.0 International](LICENSE).
- **Nota ética e de direitos autorais:** Artigos integrais protegidos por direitos autorais de editoras e postagens brutas identificáveis de redes sociais não são redistribuídos neste repositório público.
