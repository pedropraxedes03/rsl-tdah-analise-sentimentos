# Checklist PRISMA 2020 e PRISMA-S — Rastreabilidade Completa da RSL (Protocolo v5)

**Manuscrito:** *Revisão Sistemática da Literatura sobre Análise de Sentimentos e Emoções em Linguagem Natural Relacionada ao TDAH*  
**Data de referência:** 20 de novembro de 2026  

---

## Parte A — PRISMA 2020 (Page et al., 2021)

| Item | Tópico PRISMA 2020 | Localização no Manuscrito / Artefato Verificável |
|---|---|---|
| **1** | Título | Página 1 (identifica explicitamente como *Revisão Sistemática da Literatura*). |
| **2** | Resumo estruturado | Página 1 (*Abstract* e *Resumo*, 10 linhas cada: fontes, 205 únicos, 41 buscados, 1 não recuperado, 40 avaliados, 24 incluídos). |
| **3** | Justificativa (Rationale) | Seções 1 e 2 (contraste explícito com `Zhang et al. 2022` e `Poetar & Nistor 2026`). |
| **4** | Objetivos / Questões de Pesquisa | Seção 3 (`QP1`–`QP5`). |
| **5** | Critérios de elegibilidade | Seção 5.1 (`CI1`–`CI5` e `CE1`–`CE8`, com justificativa explícita para `E109` e `E116` sob `CI5`). |
| **6** | Fontes de informação | Seção 4.2 e Tabela 3 (9 buscas principais concluídas, 1 bloqueada [LILACS], 2 agregadores auxiliares nacionais [BDTD/OASISBR] e *snowballing* via OpenAlex; datas até 20/11/2026). |
| **7** | Estratégia de busca | Seção 4.1, Tabela 2, **Apêndice A** (strings 100% literais sem abreviações) e `apendice_strings_literais_prisma_s.txt`. |
| **8** | Processo de seleção | Seções 5.1 e 5.2; instrumentos de auditoria cega `rsl_tdah_amostra_kappa.csv` ($n=51$), `rsl_tdah_auditoria_40_textos_completos.csv` ($n=40$) e `calcular_kappa_orientador.py`. |
| **9** | Processo de coleta/extração | Seção 6; `rsl_tdah_extracao.csv` (26 campos incluindo ponteiros de páginas/tabelas) e `rsl_tdah_auditoria_24_extracao_vies.csv`. |
| **10a/b** | Itens de dados e variáveis | Seção 6, Tabela 5 e Tabela 7 (idioma, fonte, população, voz discursiva, paradigma afetivo, métricas globais vs. TDAH). |
| **11** | Avaliação de risco de viés nos estudos | Seção 6, Tabela 9 e `avaliacao_risco_de_vies.csv` (domínios `D1`–`D5`, âncoras operacionais, distinção relato insuficiente vs. risco alto e regra determinística global verificada em `gerar_resultados.py`), separada da rubrica própria `Q1`–`Q6` (Tabela 8). |
| **12** | Medidas de efeito | Seções 6 e 7.4 (síntese narrativa estruturada sem meta-análise estatística devido à heterogeneidade de tarefas e métricas). |
| **13a–f** | Métodos de síntese e sensibilidade | Seções 6, 7.1–7.5 e **Tabela 10** (análise de sensibilidade `N=24` vs. `N=21` sem alto risco e recortes por DSM-5, voz e validação humana). |
| **14** | Viés de relato / dependência de corpora | Seções 7.2 e 8; coluna `proveniencia_corpus_sobreposicao` em `rsl_tdah_extracao.csv` (sobreposição `Twitter-STMHD` `E114`↔`E121` e `r/ADHD`). |
| **15** | Certeza / força da evidência | Seção 7.5 e **Tabela 11** (distinguindo *evidência estabelecida*, *tendência observada* e *hipótese aberta*). |
| **16a/b** | Seleção de estudos e excluídos | Seção 5.2, Tabela 4, Figura 1, `rsl_tdah_registros.csv` e `rsl_tdah_proveniencia_unificada.csv` (`340 - 44 - 98 = 198` Via 1 + `7` exclusivos Via 2 = `205`; `41` buscados; `1` não recuperado [`E046` Lwin et al. 2026]; `40` avaliados; `16` excluídos com motivo individual; `24` incluídos). |
| **17** | Características dos estudos | Seção 7, Figura 2, Tabela 5, Tabela 6 e Tabela 7. |
| **18** | Risco de viés nos estudos | Seção 7.4 e Tabela 9 (`6` Baixo [25,0%], `15` Moderado [62,5%], `3` Alto [12,5%]). |
| **19–20** | Resultados individuais e síntese | Seções 7.1–7.5, Tabelas 5–11 e `rsl_tdah_extracao.csv`. |
| **21–22** | Dependência e robustez | Seções 7.2, 7.4 (Tabela 10) e 8. |
| **23a–d** | Discussão e limitações | Seção 8 (interpretação clínica-computacional, cobertura nacional, limites do processo e fronteira de escopo). |
| **24a–c** | Protocolo e histórico de versões | Seção 4.2, Tabela 3 e `roteiro_conducao_rsl.md` (distinção explícita entre fases prospectivas `v1`–`v2` e expansões retrospectivas documentadas `v3`–`v5`). |
| **25–26** | Financiamento e conflitos | Pesquisa acadêmica de mestrado (PPGCC/UEL), sem conflitos de interesse comerciais. |
| **27** | Disponibilidade de dados e código | Seção 6, `README.md`, `LICENSE`, `requirements.txt`, CSVs e scripts `gerar_resultados.py` / `calcular_kappa_orientador.py`. |

---

## Parte B — PRISMA-S (Rethlefsen et al., 2021)

| Item | Requisito PRISMA-S | Localização / Artefato |
|---|---|---|
| **1–4** | Nomes das bases, plataformas/interfaces, registros e fontes auxiliares | Seção 4.2, Tabela 3 e Apêndice A (CAPES CAFe/UEL para Scopus, WoS, ACM DL e APA PsycNet; IEEE Command Search; NCBI E-utilities para PubMed; `acl.bib.gz` para ACL Anthology; OJS para SOL; SciELO; APIs VuFind IBICT para BDTD/OASISBR). |
| **5–7** | Rastreamento de citações (*snowballing*) e contatos/recuperação | Seções 4.2 e 5.2; `rsl_tdah_snowballing_log.csv` (3 iterações via OpenAlex: 1.637 vínculos, 1.522 únicos); tentativas de recuperação de `E046` (Lwin et al., 2026) documentadas. |
| **8** | Estratégias completas de busca | **Apêndice A** (100% literal sem abreviações) e `apendice_strings_literais_prisma_s.txt`. |
| **9–11** | Limites, restrições, adaptações e histórico | Seções 4.1, 4.2 e Tabela 3 (sem limite inicial até 2026; EN/PT; distinção entre as 5 fontes com expansão vocabular afetiva e as demais; limite de 49.461 entradas sem resumo em `acl.bib.gz` e HTTP 403 na LILACS). |
| **12–13** |Datas das buscas e atualizações | Tabela 3, Apêndice A e `rsl_tdah_buscas.csv` (30/09/2026 a 20/11/2026). |
| **14–16** | Gestão de registros e deduplicação | Seção 5.2, `rsl_tdah_proveniencia_unificada.csv` e verificação automatizada por DOI e título normalizado em `gerar_resultados.py`. |
