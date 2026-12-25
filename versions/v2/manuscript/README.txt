Van Diest’s graph is the unique smallest witness to the D₃ versus D₄ conjecture
of Łuczak, Polcyn and Reiher
Haobo Ma and Wenlin Zhang, 24 December 2026
Creative Commons Attribution 4.0 International (CC BY 4.0)
https://creativecommons.org/licenses/by/4.0/

Build the article in this directory with Tectonic 0.17.0
    tectonic note.tex
The bibliography is part of note.tex. The first build may download TeX packages.

Run the finite checks with Python 3.9 or newer and its standard library
    python3 least.py
    python3 check.py
Keep the two scripts in the same directory. Neither needs a graph catalogue.

Theorem 1. Section 3 reduces the problem to extensions of the Grötzsch graph.
least.py generates all extensions with up to three extra vertices, up to ordering
their neighbourhoods in the fixed graph. It tests maximal triangle-freeness,
twins, sequences and isomorphism. The first line gives the counts of failing
multisets for Van Diest’s Y14 at lengths 3, 6, 9 and 12 as [0, 0, 0, 4].
The remaining lines give the table in Section 3. The numbers of separating
classes at orders 11 to 14 are 0, 0, 0 and 1.

Proposition 2. The proof works for every allowed deletion and every positive m.
check.py compares the actual failures with square complements for m = 1 to 4
in the folded cube and after deleting {0} or {0, 1}. The last column is zero
at lengths 3, 6 and 9. At length 12 it gives 40, 10 and 4 respectively. The
multiset totals include branches discarded as soon as a common neighbour
meets more than m positions. The script also checks the displayed bijection
from Y14 and the independent five-sets used in Corollary 3.

Corollary 3. The twelve labels are those of Łuczak, Polcyn and Reiher,
Figure 4.4(d), p. 14. The last part of check.py compares all 66 pairs and
counts independent sets on every square complement. Each has 18 independent
four-sets and no independent five-set. Projection of sequences proves the
statement for arbitrary blow-ups in the article.

Section 4. The final check compares the 120 pairs from the mask table of
Badalov, Section 6, with Van Diest’s graph6 string for X16 in Table 1.
The numbers of failures in X16 are 0, 0, 0, 2 in increasing order of length.

The Lean declaration luczak_polcyn_reiher_conjecture_5_3 linked in the article
and metadata.json proves existence on 16 vertices. The proof uses the folded
5-cube. The deletion, square classification and blow-up arguments are written
proofs. The minimum and uniqueness use the finite enumeration in least.py.
