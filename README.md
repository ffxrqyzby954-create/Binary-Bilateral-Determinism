# A binary bilaterally deterministic ρ-mixing process

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Bilateral_Bits.pdf) · [LaTeX source](Bilateral_Bits.tex) · [Finite checks](check_bilateral.py)

AI-assisted research preprint. It has not undergone independent peer review.

## The 1996 question

If a finite interval of observations is erased, can the remaining observations recover it exactly, even though the largest possible correlation between functions of a distant past and future tends to zero?

[Burton, Denker and Smorodinsky (1996)](https://doi.org/10.1007/BF02761036) proved a finite-state result for strong mixing and asked for maximal correlation mixing. See [Bradley (2005), Question 3, page 117](https://arxiv.org/pdf/math/0511078#page=11), which also describes Bradley’s 1986 real-valued example.

## Result

Theorem 1 gives a nonconstant stationary process on just **two symbols**. The two-sided tail generates the entire process modulo null sets. The maximal correlation between the past through zero and the future from n is at most a constant times log²(n+2) divided by √n.

- Lemma 2 recovers missing bits by parity checks on arithmetic progressions.
- Lemmas 3–4 and Corollary 5 bound prediction of any square-integrable past observable by identifying the first indices of the parity checks.
- Lemma 6 rules out a false alignment of the two visible ends after binary encoding.
- Lemma 7 controls information about the offset of the origin using a renewal coupling.

The coefficient here is the ordinary past–future ρ. The theorem does not assert interlaced ρ-star mixing.

## Verification

With TeX Live and Python 3.10 or later, run

~~~sh
pdflatex -halt-on-error Bilateral_Bits.tex
pdflatex -halt-on-error Bilateral_Bits.tex
python3 check_bilateral.py
~~~

The script checks all triples of codewords, the 17 possible stationary starting positions, the renewal arithmetic, 24,108 nonempty parity sums and 13,965 conditional Walsh projection tests. It tests finite identities. The almost sure recovery and asymptotic bounds are proved in the paper.

**MSC 2020** 60G10, 37A25, 60G25, 60E15

**Keywords** Burton, Denker, Smorodinsky, Bradley Question 3, bilateral determinism, double tail, stationary binary process, maximal correlation, rho-mixing, Walsh expansion, renewal coupling.
