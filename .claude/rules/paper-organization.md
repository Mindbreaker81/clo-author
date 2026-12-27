---
paths:
  - "paper/**"
  - "**/*.tex"
---

# Paper Organization — House Style (Tables, Figures, Structure)

This is the house layout for every paper in this project (content invariants INV-23, INV-24, INV-25).
Follow it unless the user asks otherwise: coauthors and target journals expect it, the writer-critic
deducts for deviations, and the verifier fails on them. It is the single source for float placement,
Table 1, the table and figure wrappers, and section order; other rules point here for those topics.

**Reference exemplars.** Keep one or two well-organized prior papers as the local gold standard and open
them when a case isn't covered here (set the paths in `.claude/state/` if you want them remembered).

---

## 1. Float placement — collect at the END, never inline

Section files (`sections/*.tex`) contain **only prose and `\cref{}` cross-references — no floats.**
All tables and figures live in `main.tex` in two dedicated blocks placed **after** the body
(after `\printbibliography`, or after the last text section), in this order:

```
... \input{sections/...} ...        % all text, no floats
\clearpage
\small \printbibliography
% ============================================================
% TABLES
% ============================================================
\clearpage
\begin{table}[p] ... \end{table}    % each table, separated by \clearpage when large
% ============================================================
% FIGURES
% ============================================================
\clearpage
\begin{figure}[p] ... \end{figure}  % each figure
\begin{appendices} ... \end{appendices}   % appendix floats follow the same conventions
```

- Big exhibits use `[p]` (own page); smaller ones `[htbp]`. Insert `\clearpage` between full-page floats.
- Wide tables/figures use `\begin{landscape} ... \end{landscape}` (pdflscape).
- The reader navigates by `\cref{tab:x}` / `\cref{fig:y}` from the text; LaTeX places the floats at the end.

## 2. Table 1 follows the clinical study design

Show units, group sizes and missingness. For randomized trials describe baseline characteristics by arm without baseline significance tests. For diagnostic studies identify the reference groups and verification status. For reviews describe included studies. Match the journal requirements.

## 3. Canonical table wrapper

R/Julia/Python export a **bare `tabular`** (no float, no caption, no notes). `main.tex` wraps it:

```latex
\begin{table}[p]                      % [htbp] for small tables
\small
\centering
\begin{threeparttable}
\captionsetup{font=small, skip=1em}
\caption{Descriptive Title (Cohort/Method)}
\label{tab:xxx}
\input{tables/scriptNN_name/file.tex} % bare tabular
\begin{tablenotes}[flushleft]
\small
\setlength{\leftskip}{0em}
\item \footnotesize\textit{Notes:} <sample> <variable definitions> <specification columns>
  <SE clustering> <significance stars>.
\end{tablenotes}
\end{threeparttable}
\end{table}
```

**Notes are exhaustive** (4–8 sentences): the estimating sample and N, what each variable is, what
each numbered specification adds, the FE structure, the SE clustering level, and the star thresholds.

- **tabularray variant** (hand-written multi-panel with interactions): use
  `\inputtblr{\input{...}}` then `\par\vspace{0.3em}\parbox{\linewidth}{\scriptsize \textit{Notes:} ...}`
  instead of `threeparttable`/`tablenotes`.
- Booktabs rules only (`\toprule/\midrule/\bottomrule`), no `\hline`, no vertical rules.
- Stars `^{*}p<0.10, ^{**}p<0.05, ^{***}p<0.01` (omit stars for AEA targets — see `content-standards.md`).
- "Total effect" rows (sums of base + interaction) report **delta-method SEs in brackets**.

## 4. Canonical figure wrapper (multi-panel)

```latex
\begin{figure}[p]
    \centering \singlespacing
    \caption{Descriptive Title (Method)}\label{fig:xxx}   % caption ABOVE the panels
    \begin{subfigure}[b]{0.48\linewidth}                  % 0.32 for 3-up, 0.48 for 2-up
        \centering
        \caption{Panel Title}                             % short panel label
        \includegraphics[width=\textwidth]{figures/scriptNN_name/panel_a.pdf}
    \end{subfigure}
    \begin{subfigure}[b]{0.48\linewidth}
        \centering
        \caption{Panel Title}
        \includegraphics[width=\textwidth]{figures/scriptNN_name/panel_b.pdf}
    \end{subfigure}
\end{figure}
```

- The overall `\caption{}`+`\label{}` sit at the **top** of the figure; panel sub-captions are short.
- Exported PDFs are **bare** — no titles/subtitles inside the plot (INV-12). Axis labels publication-quality.
- Single-panel: `\includegraphics[width=0.8\textwidth]`. Vector PDF (PNG only for maps/rasters).

## 5. Section order

Use the target journal's headings. A typical clinical manuscript includes a structured abstract, introduction, methods, results, discussion, limitations and disclosures. State ethics and registration in the appropriate sections.

## 6. Captions and provenance

Identify populations, outcomes, units, denominators and missing values. Use descriptive captions such as *Reference test results by bronchoscopy finding*. Keep generated exhibits traceable to scripts. For manual synthesis document each exhibit in the extraction ledger.

## 7. Exhibit order

Start with participant flow or study selection. Present characteristics, primary results, harms and sensitivity analyses in a sequence appropriate to the design.
