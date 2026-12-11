# Replay receipt (release 0.1.0-candidate; reused for 0.1.1-candidate)

Version 0.1.1-candidate changes documentation only: three pair counts in VERIFICATION.md, the DOI line of manuscript.tex (and so the rebuilt manuscript.pdf), README.md, AI_INDEX.md, SHA256SUMS and these release records. code/checks.py, code/figure.py, code/expected_output.txt and figures/figure1.pdf are byte-identical to 0.1.0-candidate (checked by hash at release), so the replay below applies to them unchanged and was not repeated.

Fresh copy of the frozen candidate, run from `code/` (started 2026-12-11T13:12:36Z, ended 2026-12-11T13:26:18Z):

    python3.14 -B checks.py

- Interpreter: CPython 3.14.7, SymPy 1.14.0, flags optimize 0; Singular 4.4.1; one core (OMP/BLAS threads 1); macOS arm64.
- Result: exit 0; all 77 recorded lines of code/expected_output.txt reproduced exactly; the 78th line was 'elapsed 815.1 s' (wall time 815.5 s, peak resident memory 0.27 GB).
- Comparison used: `grep -v '^elapsed ' full.txt | diff - expected_output.txt`. The final `elapsed ... s` line records wall time and is not part of `expected_output.txt`.
- `checks.py` contains one `assert` (the inverse coefficients equal the Lewis-Perry-Straub multinomial formula); run it without `-O` so that this cross-check stays active.
- After the replay only the DOI line in manuscript.tex, the rebuilt manuscript.pdf, README.md (DOI line, comparison instructions, file table), AI_INDEX.md (DOI and links line), SHA256SUMS and these release records changed; no code or recorded output changed.
- GitHub CI (Linux) runs `sha256sum -c SHA256SUMS` and `python -B checks.py --quick`, and requires every printed line except `elapsed` to be one of the lines of `expected_output.txt`, in order, with the expected count.
