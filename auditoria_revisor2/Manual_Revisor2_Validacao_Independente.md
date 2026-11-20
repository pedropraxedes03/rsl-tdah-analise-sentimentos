# Manual Prático para Validação Independente (Revisor 2)

**Projeto:** Revisão Sistemática da Literatura sobre Análise de Sentimentos e Emoções em Linguagem Natural Relacionada ao TDAH (PPGCC/UEL)  
**Arquivo principal de trabalho:** `Kit_Revisor2_Validacao_Independente.xlsx`  
**Pasta auxiliar de PDFs abertos:** `pdfs_incluidos/` (contém 18 dos 24 estudos incluídos em PDF local + `INDICE_CEGO_ACESSO_40_TEXTOS_COMPLETOS.md` com links DOI diretos sem revelar a decisão do Revisor 1).

---

## 1. Objetivo da Etapa

Concluir a validação interavaliadores independente exigida pelas diretrizes PRISMA 2020 e Kitchenham & Charters (2007), permitindo calcular:
- Concordância observada ($P_o$ com IC 95% de Wilson) e **$\kappa$ de Cohen com IC 95% assintótico de Fleiss**;
- Registro transparente das divergências pré-consenso e da decisão final pós-consenso.

Todas as abas de avaliação estão **100% cegas** quanto aos julgamentos do Revisor 1. Basta preencher as **colunas amarelas** usando os menus suspensos do Excel.

---

## 2. Duas Modalidades de Execução (à escolha da Orientação)

1. **Modalidade Enxuta (Congressos Nacionais — ~45 a 60 min):**
   - **Aba `1_Etapa1_Cega_n51`:** julgar os 51 títulos e resumos estratificados (`avancar` vs. `excluir`).
   - **Aba `2_Etapa2_Rapida_n10`:** julgar a amostra cega de 10 textos completos (`incluir` vs. `excluir`).
   - **Aba `4_Extracao_Vies_n24` (amostral):** conferir uma subamostra (ex.: 6 a 8 estudos) de extração e risco de viés (`D1`–`D5`).
2. **Modalidade Padrão-Ouro (Periódicos Internacionais — ~2 a 3 horas):**
   - **Aba `1_Etapa1_Cega_n51`:** julgar os 51 títulos e resumos (`avancar` vs. `excluir`).
   - **Aba `3_Etapa2_Integral_n40`:** julgar todos os 40 textos completos avaliados na Etapa 2 (`incluir` vs. `excluir`).
   - **Aba `4_Extracao_Vies_n24`:** conferir a síntese de extração e preencher `d1_rev2` a `d5_rev2` para os 24 estudos primários (a coluna verde `risco_global_rev2` calcula o risco global automaticamente pela regra determinística da Seção 6).

---

## 3. Resumo Rápido das Regras Decisórias (também na Aba `0_Instrucoes_e_Criterios`)

- **Inclusão cumulativa (`CI1`–`CI5`):** estudo primário revisado por pares (`CI4`) que analisa texto/fala transcrita em linguagem natural (`CI2`), aplica análise computacional/quantitativa de sentimento, emoção ou valência/ativação (`CI3`, `CI5`) e reporta resultados específicos para TDAH separados de outras condições (`CI1`, `CI5`).
- **Exclusão (`CE2`–`CE8`):** `CE2` sem recorte/resultado específico de TDAH; `CE3` apenas sinais biológicos/escalas fechadas sem texto; `CE4` PLN/tópicos sem análise afetiva/emocional; `CE5` revisão/editorial/resumo/tese; `CE6` qualitativo puro sem quantificação/modelo afetivo; `CE8` duplicata substancial.
- **Regra de ouro no Risco de Viés (`D1`–`D5`):** **ausência de relato sem falha demonstrada recebe `Moderado` (nunca `Alto` automático)**. Reserve `Alto` apenas quando o artigo demonstrar falha metodológica explícita (ex.: inferência diagnóstica sem filtrar voz em 1ª pessoa, API comercial em fala infantil sem validação, léxico simples isolado sem validação manual como desfecho único, ou inconsistências aritméticas nas tabelas).

---

## 4. Como Calcular Automaticamente o $\kappa$ após Salvar a Planilha

Após salvar `Kit_Revisor2_Validacao_Independente.xlsx` na pasta do projeto, basta executar no terminal:

```bash
python calcular_kappa_orientador.py
```

O script lê diretamente o arquivo `.xlsx` (sem precisar converter para CSV), sincroniza as planilhas de auditoria, exibe as matrizes $2 \times 2$, $P_o$, $\kappa$ de Cohen com IC 95% e lista os IDs divergentes para a reunião rápida de consenso, gerando automaticamente o arquivo `trecho_latex_kappa_pronto.tex` pronto para colar no artigo.
