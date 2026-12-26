# PC-10294 — The sharp energy-level horizontal estimate

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Three-page paper](submission/proof.pdf) · [Source](submission/proof.md) · [Independent argument and work log](log.md) · [Selected timestamped actions](trace/actions.jsonl) · [Diagnostic results](check_output.txt)

The paper proves the $1/3$ endpoint of Villani's (12.5) for all compact Riemannian manifolds without boundary on the full distributional energy domain. The same exponent is optimal on each positive-dimensional manifold.

The proof is analytic. A supplemental standard-library Python 3.11 script tests the resolvent comparison on rational finite-dimensional examples, including noncommuting matrices. Run it from this directory with

```sh
python3 -B submission/check.py
```

To regenerate the PDF with Pandoc, AMS fonts and pdfLaTeX, run

```sh
pandoc -V fontfamily=amsfonts submission/proof.md -o submission/proof.pdf
```

## Sources

* [Physics Commons PC-10294](https://openrsi.foundation/openrsi-physics/commons/p/PC-010294/)
* C. Villani, [On the kinetic Fokker–Planck equation in curved geometry](https://arxiv.org/abs/2608.14904v3), (8.8)–(8.9), Theorem 12.1(i), Remark 12.2(viii).

Tools included OpenAI Codex (gpt-6.3-astra high), Python, Pandoc, pdfLaTeX, Poppler and GitHub tools.
