# A joint estimate for local transversals

**Tony Montero Canete · 23 December 2026 · Partial result on [Erdős problem 616](https://erdosproblemaday.com/problem/616)**

[Read the paper](output/pdf/paper.pdf) · [LaTeX source](paper.tex) · [Research log in Spanish](RESEARCH.md) · [Reproduced checks](checks.txt)

Suppose every nonempty subfamily of an $r$-uniform hypergraph whose union has at most $3r-3$ vertices has a common vertex, where $r\ge 3$. Write $T(r)$ for the best universal upper bound on the minimum size of a set meeting every edge. The paper proposes

$$T(r)\le \left\lceil\frac{5500(r+2)}{27501}\right\rceil.$$

The exact function remains open. [Roldan’s December 22 result, part B](https://erdosproblemaday.com/submission/uk2ps5) gives $\lceil 40000(r+2)/200001\rceil$. At $r=27501k-2$, for every positive integer $k$, the new expression is smaller by $\lceil34500k/200001\rceil$.

| Edge size | Roldan, part B | This paper |
| ---: | ---: | ---: |
| 27498 | 5500 | 5500 |
| 27499 | 5501 | 5500 |
| 27500 | 5501 | 5501 |

These are upper bounds. The construction described in the [working report](https://erdosproblemaday.com/report/616) still leaves a gap.

## How to check the argument

Section 3 estimates all three losses together. Section 4 compares two intersections according to whether a third edge meets them in more than $t$ points. In Section 5 the sizes of four sets cancel from a lower bound for their union. Section 6 uses only the two least expensive directions. The paper includes the prior arguments it uses, with attribution to Erdős, Hajnal and Tuza, [Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-616-local-transversals/), [López](https://github.com/Javilop/erdos-616-local-transversals) and [Roldan](https://github.com/nanolabs-studio/erdos-616-local-transversal-bound).

Run `make check` with Python 3.10 or later and standard Unix tools. No Python packages or downloaded data are required. The three scripts also run individually.

- [check_front.py](check_front.py) verifies the affine bounds on the list estimates using rational arithmetic.
- [check_exchange.py](check_exchange.py) enumerates small examples of nested comparisons and cancellation, including tight examples for the overlap inequalities alone.
- [check_finish.py](check_finish.py) checks constants, rounding, and the final exclusion including an extra part of the triple intersection.

The proof is independent of these finite checks. To rebuild the PDF, run `make pdf` with pdfLaTeX, Latin Modern and the packages listed in the preamble. The output is `output/pdf/paper.pdf`.

Tony Montero Canete directed this work. OpenAI Codex (GPT-6) developed the mathematical argument, wrote the paper and code, and ran the checks. A separate GPT-6 agent conducted an adversarial review. The result awaits external assessment. No human or formal verification is claimed.
