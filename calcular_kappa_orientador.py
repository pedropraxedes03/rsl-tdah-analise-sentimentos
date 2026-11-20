# -*- coding: utf-8 -*-
"""
Calcula concordancia observada (Po com IC 95% de Wilson), concordancia ao acaso (Pe),
coeficiente Kappa de Cohen com erro-padrao assintotico e IC 95% (Fleiss et al., 2003),
alem de Kappa ponderado quadratico na matriz de Risco de Vies (n=24), lendo automaticamente:
  - Kit_Revisor2_Validacao_Independente.xlsx (se preenchido no Excel, via biblioteca padrao Python,
    sincronizando de volta para os 4 arquivos .csv), OU
  - diretamente os 4 arquivos .csv de auditoria cega.

Quando as abas principais sao concluidas pelo Revisor 2, gera automaticamente
'trecho_latex_kappa_pronto.tex' pronto para colar no manuscrito.
Importante: nunca atribuir valores estimados ou simulados ao Kappa.
"""
import csv
import math
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

def resolve_proj_file(name: str) -> Path:
    for folder in (Path("."), Path("dados"), Path("auditoria_revisor2"), Path("../dados"), Path("../auditoria_revisor2")):
        cand = folder / name
        if cand.exists():
            return cand
    return Path(name)


triagem_file = resolve_proj_file("rsl_tdah_triagem.csv")
rob_file = resolve_proj_file("avaliacao_risco_de_vies.csv")
xlsx_file = resolve_proj_file("Kit_Revisor2_Validacao_Independente.xlsx")
s1_file = resolve_proj_file("rsl_tdah_amostra_kappa.csv")
s2_10_file = resolve_proj_file("rsl_tdah_auditoria_etapa2_extracao.csv")
s2_40_file = resolve_proj_file("rsl_tdah_auditoria_40_textos_completos.csv")
ext24_file = resolve_proj_file("rsl_tdah_auditoria_24_extracao_vies.csv")


def compute_global_rob(d1: str, d2: str, d3: str, d4: str, d5: str) -> str:
    vals = [d.strip() for d in (d1, d2, d3, d4, d5)]
    if any(v not in ("Baixo", "Moderado", "Alto", "NA") for v in vals):
        return ""
    app = [v for v in vals if v != "NA"]
    if not app:
        return ""
    n_a = sum(1 for v in app if v == "Alto")
    n_b = sum(1 for v in app if v == "Baixo")
    if n_a >= 2:
        return "Alto"
    if n_a == 0 and vals[3] == "Baixo" and (n_b / len(app)) >= 0.50:
        return "Baixo"
    return "Moderado"


def read_xlsx_sheets_stdlib(path: Path) -> dict:
    """Le planilhas .xlsx usando apenas zipfile + xml.etree.ElementTree (zero dependencias externas)."""
    ns = {"main": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    out = {}
    if not path.exists():
        return out
    with zipfile.ZipFile(path, "r") as zf:
        shared = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root_ss = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root_ss.findall("main:si", ns):
                texts = [t.text or "" for t in si.findall(".//main:t", ns)]
                shared.append("".join(texts))

        wb_root = ET.fromstring(zf.read("xl/workbook.xml"))
        rels_root = ET.fromstring(zf.read("xl/_rels/workbook.xml.rels"))
        rel_map = {rel.attrib["Id"]: rel.attrib["Target"] for rel in rels_root}

        for sh in wb_root.findall(".//main:sheet", ns):
            name = sh.attrib["name"]
            rid = sh.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id", "")
            target = "xl/" + rel_map[rid].lstrip("/")
            if target not in zf.namelist():
                continue
            sroot = ET.fromstring(zf.read(target))
            rows_parsed = []
            for row_el in sroot.findall(".//main:sheetData/main:row", ns):
                row_dict = {}
                for c_el in row_el.findall("main:c", ns):
                    ref = c_el.attrib.get("r", "")
                    col_letters = re.match(r"([A-Z]+)", ref).group(1)
                    col_idx = 0
                    for ch in col_letters:
                        col_idx = col_idx * 26 + (ord(ch) - ord("A") + 1)
                    col_idx -= 1
                    ctype = c_el.attrib.get("t", "")
                    v_el = c_el.find("main:v", ns)
                    is_el = c_el.find("main:is", ns)
                    val = ""
                    if ctype == "s" and v_el is not None and v_el.text is not None:
                        val = shared[int(v_el.text)]
                    elif ctype == "inlineStr" and is_el is not None:
                        val = "".join(t.text or "" for t in is_el.findall(".//main:t", ns))
                    elif v_el is not None and v_el.text is not None:
                        val = v_el.text
                    row_dict[col_idx] = val.strip()
                if row_dict:
                    max_c = max(row_dict.keys())
                    rows_parsed.append([row_dict.get(i, "") for i in range(max_c + 1)])
            if len(rows_parsed) >= 2:
                headers = [h.replace(" (Auto)", "").strip() for h in rows_parsed[0]]
                recs = []
                for rvals in rows_parsed[1:]:
                    padded = rvals + [""] * max(0, len(headers) - len(rvals))
                    recs.append(dict(zip(headers, padded[:len(headers)])))
                out[name] = recs
    return out


def sync_from_xlsx_if_filled():
    sheets = read_xlsx_sheets_stdlib(xlsx_file)
    if not sheets:
        return
    # Sync Tab 1 -> s1_file
    if "1_Etapa1_Cega_n51" in sheets and s1_file.exists():
        xmap = {r["id"]: r for r in sheets["1_Etapa1_Cega_n51"] if r.get("id")}
        if any(r.get("decisao_revisor2_etapa1") for r in xmap.values()):
            with open(s1_file, encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
                flds = list(rows[0].keys())
            for r in rows:
                xr = xmap.get(r["id"], {})
                if xr.get("decisao_revisor2_etapa1"):
                    r["decisao_revisor2_etapa1"] = xr["decisao_revisor2_etapa1"]
                if xr.get("observacao_revisor2"):
                    r["observacao_revisor2"] = xr["observacao_revisor2"]
            with open(s1_file, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=flds)
                w.writeheader()
                w.writerows(rows)

    # Sync Tab 2 -> s2_10_file
    if "2_Etapa2_Rapida_n10" in sheets and s2_10_file.exists():
        xmap = {r["id"]: r for r in sheets["2_Etapa2_Rapida_n10"] if r.get("id")}
        if any(r.get("decisao_revisor2_texto_completo") for r in xmap.values()):
            with open(s2_10_file, encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
                flds = list(rows[0].keys())
            for r in rows:
                xr = xmap.get(r["id"], {})
                for k in ("decisao_revisor2_texto_completo", "motivo_exclusao_revisor2", "conferencia_extracao_revisor2_ok", "observacoes_revisor2"):
                    if xr.get(k):
                        r[k] = xr[k]
            with open(s2_10_file, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=flds)
                w.writeheader()
                w.writerows(rows)

    # Sync Tab 3 -> s2_40_file
    if "3_Etapa2_Integral_n40" in sheets and s2_40_file.exists():
        xmap = {r["id"]: r for r in sheets["3_Etapa2_Integral_n40"] if r.get("id")}
        if any(r.get("decisao_revisor2_pre_consenso") for r in xmap.values()):
            with open(s2_40_file, encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
                flds = list(rows[0].keys())
            for r in rows:
                xr = xmap.get(r["id"], {})
                for k in ("decisao_revisor2_pre_consenso", "criterio_exclusao_revisor2", "decisao_pos_consenso", "registro_resolucao"):
                    if xr.get(k):
                        r[k] = xr[k]
            with open(s2_40_file, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=flds)
                w.writeheader()
                w.writerows(rows)

    # Sync Tab 4 -> ext24_file
    if "4_Extracao_Vies_n24" in sheets and ext24_file.exists():
        xmap = {r["id"]: r for r in sheets["4_Extracao_Vies_n24"] if r.get("id")}
        if any(r.get("extracao_dados_conferida_revisor2") or r.get("d1_rev2") for r in xmap.values()):
            with open(ext24_file, encoding="utf-8-sig") as f:
                rows = list(csv.DictReader(f))
                flds = list(rows[0].keys())
            for r in rows:
                xr = xmap.get(r["id"], {})
                for k in ("extracao_dados_conferida_revisor2", "d1_rev2", "d2_rev2", "d3_rev2", "d4_rev2", "d5_rev2", "divergencias_antes_consenso", "consenso_final"):
                    if xr.get(k):
                        r[k] = xr[k]
                auto_g = compute_global_rob(r["d1_rev2"], r["d2_rev2"], r["d3_rev2"], r["d4_rev2"], r["d5_rev2"])
                if auto_g:
                    r["risco_global_rev2"] = auto_g
            with open(ext24_file, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=flds)
                w.writeheader()
                w.writerows(rows)


def norm_dec(val: str, pos_toks: tuple, neg_toks: tuple) -> str:
    v = (val or "").strip().lower()
    if v in pos_toks:
        return "pos"
    if v in neg_toks:
        return "neg"
    return ""


def wilson_ci(k: int, n: int, z: float = 1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def report_kappa(pairs, label: str, pos_lbl: str, neg_lbl: str):
    n = len(pairs)
    pp = sum(1 for _, a, b in pairs if a == "pos" and b == "pos")
    pn = sum(1 for _, a, b in pairs if a == "pos" and b == "neg")
    np_ = sum(1 for _, a, b in pairs if a == "neg" and b == "pos")
    nn = sum(1 for _, a, b in pairs if a == "neg" and b == "neg")

    po = (pp + nn) / n
    lo_po, hi_po = wilson_ci(pp + nn, n)
    p1 = (pp + pn) / n
    p2 = (pp + np_) / n
    pe = (p1 * p2) + ((1.0 - p1) * (1.0 - p2))

    print(f"\n[{label}] Matriz 2x2 pre-consenso (R1 x R2): "
          f"{pos_lbl}/{pos_lbl}={pp}, {pos_lbl}/{neg_lbl}={pn}, {neg_lbl}/{pos_lbl}={np_}, {neg_lbl}/{neg_lbl}={nn}")
    print(f"[{label}] Concordancia observada (Po): {po*100:.1f}% ({pp+nn}/{n}) [IC 95% Wilson: {lo_po*100:.1f}% a {hi_po*100:.1f}%]")
    print(f"[{label}] Concordancia esperada ao acaso (Pe): {pe*100:.1f}%")
    res = {"po": po, "lo_po": lo_po, "hi_po": hi_po, "kappa": None, "lo_k": None, "hi_k": None, "n": n}
    if math.isclose(1.0 - pe, 0.0, abs_tol=1e-12):
        print(f"[{label}] Kappa de Cohen: indefinido (Pe = 1,0; ausencia de variancia marginal).")
    else:
        kappa = (po - pe) / (1.0 - pe)
        se_k = math.sqrt(max(0.0, po * (1.0 - po)) / (n * ((1.0 - pe) ** 2)))
        lo_k, hi_k = max(-1.0, kappa - 1.96 * se_k), min(1.0, kappa + 1.96 * se_k)
        print(f"[{label}] Kappa de Cohen: {kappa:.3f} (EP = {se_k:.3f}; IC 95%: [{lo_k:.3f}, {hi_k:.3f}])")
        res.update({"kappa": kappa, "lo_k": lo_k, "hi_k": hi_k})
    diffs = [rid for rid, a, b in pairs if a != b]
    if diffs:
        print(f"[{label}] Divergencias pre-consenso para resolucao documentada ({len(diffs)}): {', '.join(diffs)}")
    return res


def quadratic_weighted_kappa_3class(pairs_ord):
    """Calcula Kappa ponderado quadratico em 3 classes ordinais: 0=Baixo, 1=Moderado, 2=Alto."""
    n = len(pairs_ord)
    if n == 0:
        return None
    obs = [[0, 0, 0] for _ in range(3)]
    r1_m = [0, 0, 0]
    r2_m = [0, 0, 0]
    for _, i, j in pairs_ord:
        obs[i][j] += 1
        r1_m[i] += 1
        r2_m[j] += 1
    num_obs = 0.0
    num_exp = 0.0
    for i in range(3):
        for j in range(3):
            w = ((i - j) ** 2) / 4.0
            num_obs += w * (obs[i][j] / n)
            num_exp += w * ((r1_m[i] / n) * (r2_m[j] / n))
    if math.isclose(num_exp, 0.0, abs_tol=1e-12):
        return None
    return 1.0 - (num_obs / num_exp)


sync_from_xlsx_if_filled()

with open(triagem_file, encoding="utf-8-sig") as f:
    tri = list(csv.DictReader(f))

POS_S1 = ("avancar", "avançar", "incluir", "incluir_texto_completo", "sim", "1")
NEG_S1 = ("excluir", "nao", "não", "0")
POS_S2 = ("incluir", "sim", "1")
NEG_S2 = ("excluir", "nao", "não", "0")

r1_s1 = {r["id"]: norm_dec(r["decisao_titulo_resumo"], POS_S1, NEG_S1) for r in tri}
r1_s2 = {r["id"]: norm_dec(r["decisao_texto_completo"], POS_S2, NEG_S2)
         for r in tri if r["decisao_texto_completo"] in ("incluir", "excluir")}

latex_snippets = []

# 1. Etapa 1 (n=51)
with open(s1_file, encoding="utf-8-sig") as f:
    s1_rows = list(csv.DictReader(f))
s1_adv = sum(1 for r in s1_rows if r1_s1[r["id"]] == "pos")
tot_adv = sum(1 for v in r1_s1.values() if v == "pos")
pairs_s1 = [(r["id"], r1_s1[r["id"]], norm_dec(r.get("decisao_revisor2_etapa1", ""), POS_S1, NEG_S1))
            for r in s1_rows if norm_dec(r.get("decisao_revisor2_etapa1", ""), POS_S1, NEG_S1)]

print(f"=== 1. ETAPA 1 (Titulo e Resumo) — Amostra cega: n={len(s1_rows)} ({len(s1_rows)/len(tri)*100:.1f}% de {len(tri)} unicos) ===")
print(f"  Estrato R1 na amostra: {s1_adv} avancar ({s1_adv/len(s1_rows)*100:.1f}%) e {len(s1_rows)-s1_adv} excluir "
      f"(proporcao global: {tot_adv}/{len(tri)} = {tot_adv/len(tri)*100:.1f}%)")
if len(pairs_s1) < len(s1_rows):
    print(f"  Status: {len(s1_rows)-len(pairs_s1)}/{len(s1_rows)} pendentes em 'decisao_revisor2_etapa1' ({s1_file.name}).")
else:
    r_k1 = report_kappa(pairs_s1, "Etapa 1 (n=51)", "Avancar", "Excluir")
    if r_k1["kappa"] is not None:
        latex_snippets.append(
            f"% Etapa 1 (n=51):\n"
            f"Na Etapa~1 ($n=51$), obteve-se concordância observada $P_o = {r_k1['po']*100:.1f}\\%$ "
            f"(IC~95\\%: {r_k1['lo_po']*100:.1f}\\%--{r_k1['hi_po']*100:.1f}\\%) e $\\kappa = {r_k1['kappa']:.2f}$ "
            f"(IC~95\\%: {r_k1['lo_k']:.2f}--{r_k1['hi_k']:.2f})."
        )

# 2. Etapa 2 amostral (n=10) e integral (n=40)
for fpath, col, title in [
    (s2_10_file, "decisao_revisor2_texto_completo", "2. ETAPA 2 AMOSTRAL (n=10 de 40 textos integrais)"),
    (s2_40_file, "decisao_revisor2_pre_consenso", "3. ETAPA 2 INTEGRAL (todos os 40 textos integrais)"),
]:
    if fpath.exists():
        with open(fpath, encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        pairs = [(r["id"], r1_s2[r["id"]], norm_dec(r.get(col, ""), POS_S2, NEG_S2))
                 for r in rows if norm_dec(r.get(col, ""), POS_S2, NEG_S2)]
        print(f"\n=== {title} ===")
        if len(pairs) < len(rows):
            print(f"  Status: {len(rows)-len(pairs)}/{len(rows)} pendentes em '{col}' ({fpath.name}).")
        else:
            r_k2 = report_kappa(pairs, title.split("—")[0].strip(), "Incluir", "Excluir")
            if r_k2["kappa"] is not None:
                latex_snippets.append(
                    f"% {title}:\n"
                    f"Na Etapa~2 ($n={r_k2['n']}$), obteve-se $P_o = {r_k2['po']*100:.1f}\\%$ "
                    f"(IC~95\\%: {r_k2['lo_po']*100:.1f}\\%--{r_k2['hi_po']*100:.1f}\\%) e $\\kappa = {r_k2['kappa']:.2f}$ "
                    f"(IC~95\\%: {r_k2['lo_k']:.2f}--{r_k2['hi_k']:.2f})."
                )

# 3. Auditoria dos 24 incluidos (Extracao + Risco de Vies D1-D5)
if ext24_file.exists() and rob_file.exists():
    with open(ext24_file, encoding="utf-8-sig") as f:
        erows = list(csv.DictReader(f))
    with open(rob_file, encoding="utf-8-sig") as f:
        rob_r1 = {r["id"]: r for r in csv.DictReader(f)}
    done_ext = sum(1 for r in erows if (r.get("extracao_dados_conferida_revisor2") or "").strip())
    ord_map = {"Baixo": 0, "Moderado": 1, "Alto": 2}
    rob_pairs = []
    for r in erows:
        g2 = (r.get("risco_global_rev2") or "").strip() or compute_global_rob(
            r.get("d1_rev2", ""), r.get("d2_rev2", ""), r.get("d3_rev2", ""), r.get("d4_rev2", ""), r.get("d5_rev2", "")
        )
        if g2 in ord_map:
            rob_pairs.append((r["id"], ord_map[rob_r1[r["id"]]["risco_global"]], ord_map[g2]))
    print(f"\n=== 4. AUDITORIA DOS 24 INCLUIDOS (Extracao + Risco de Vies D1-D5) ===")
    if done_ext < len(erows) or len(rob_pairs) < len(erows):
        print(f"  Status: extracao {len(erows)-done_ext}/{len(erows)} pendentes | risco de vies {len(erows)-len(rob_pairs)}/{len(erows)} pendentes ({ext24_file.name}).")
    else:
        exact_rob = sum(1 for _, a, b in rob_pairs if a == b)
        po_rob = exact_rob / len(rob_pairs)
        qwk = quadratic_weighted_kappa_3class(rob_pairs)
        print(f"  Concordancia exata no Risco Global (n=24): {po_rob*100:.1f}% ({exact_rob}/24)")
        if qwk is not None:
            print(f"  Kappa ponderado quadratico (Risco Global B/M/A): {qwk:.3f}")
            latex_snippets.append(
                f"% Risco de Vies (n=24):\n"
                f"Na avaliação independente de risco de viés ($n=24$), a concordância exata no risco global foi de "
                f"${po_rob*100:.1f}\\%$ ($\\kappa_w = {qwk:.2f}$)."
            )

if latex_snippets:
    Path("trecho_latex_kappa_pronto.tex").write_text("\n\n".join(latex_snippets) + "\n", encoding="utf-8")
    print("\nOK: 'trecho_latex_kappa_pronto.tex' gerado automaticamente com os valores reais auditados.")
