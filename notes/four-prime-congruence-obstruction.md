# Four-prime nonintegrality: an exact congruence certificate

This supporting note treats the named remaining four-prime instance $(2,3,4,5)$, and more generally a large periodic family of positive exponent quadruples. It is independent of the focused three-prime manuscript and does not change its authorship, submission arrangements or claims.

## Statement

Let $p_1,p_2,p_3,p_4$ be distinct primes and $a_i\ge1$, and let $G$ be the ideal-intersection graph of $\mathbb Z/(\prod_i p_i^{a_i})$, with nonzero proper ideals as its vertices and nonzero intersection as adjacency. Use exactly the coordinate convention and weighted support reduction in the collaboration's public [three-prime quotient checker](https://github.com/the-omega-institute/ideal-intersection-laplacian/blob/b93becea662a746badeadba42fdc3d3eb3db9382/scripts/check_six_support_quotient.py). The public [placement note](https://github.com/the-omega-institute/ideal-intersection-laplacian/blob/b93becea662a746badeadba42fdc3d3eb3db9382/notes/classification-core-placement.md) explicitly lists $(2,3,4,5)$ as an open case; the public [double-pair supporting note](https://github.com/the-omega-institute/ideal-intersection-laplacian/blob/6d491f77b35dec808fc777b69939c56cdae5dc02/notes/four-prime-double-pair-completion.md) also leaves it open.

**Result.** The graph is Laplacian nonintegral for every permutation of $(2,3,4,5)$. In fact, the same conclusion holds whenever the residues of the four exponents modulo three are a permutation of any of
$$
(0,1,2,2),\quad(1,1,2,2),\quad(1,2,2,2).
$$
A complete exact splitting test modulo $2,3,5,7,11,13$ further proves nonintegrality on at least $813,211,716,509,715,600$ of the $813,244,863,240,810,000=30030^4$ ordered exponent residue quadruples modulo $30030$; equivalently a fraction $29,632,971,727/29,634,179,575$. This means an entire periodic family of positive exponent tuples, not a statistical sample.

## Support quotient and spectral transfer

An ideal is represented by a vector $v=(v_i)$ with $0\le v_i\le a_i$, omitting the zero vector and the terminal vector $a$. Define its support $S(v)=\{i:v_i<a_i\}$. Two distinct ideals intersect nontrivially exactly when their supports intersect, since the intersection vector is their componentwise maximum. The nonempty proper subsets of $\{1,2,3,4\}$ give fourteen support types; type $S$ has multiplicity
$$
w(S)=\prod_{i\in S}a_i.
$$
Full-support vertices are universal in $G$, hence isolated in the complement $\overline G$. The support-constant functions on the remaining complement vertices give an invariant subspace of its Laplacian. In the obvious coordinate basis its restriction is the $14\times14$ integer matrix $Q$ with
$$
Q_{S,T}=\begin{cases}
-w(T)&S\ne T,\ S\cap T=\varnothing,\\
0&S\ne T,\ S\cap T\ne\varnothing,\\
\sum_{U:\,U\cap S=\varnothing}w(U)&S=T .
\end{cases}
$$
The diagonal sum runs over the fourteen proper nonempty support types. Since the complement Laplacian is symmetric, the restriction has real eigenvalues and its eigenvectors lift to genuine complement eigenvectors. If one eigenvalue $\lambda$ is nonintegral, then it is nonzero. The lifted eigenvector, extended by zero on the isolated vertices, is orthogonal to the all-ones vector. The identity $L(G)+L(\overline G)=|V(G)|I-J$ gives an actual original-graph eigenvalue $|V(G)|-\lambda$, also nonintegral. It is enough, therefore, to show that not all roots of $\chi_Q(x)$ are integers.

Since $\chi_Q$ is monic with integer coefficients, if every root were an integer then its reduction modulo any prime $q$ would split completely into linear factors, counting multiplicities. The entries of $Q$ are integer polynomials in the exponents, so the reduced characteristic polynomial only depends on their residues modulo $q$. Zero residue representatives are used only to evaluate this polynomial identity modulo $q$; no zero-exponent graph is claimed.

## The named instance

For the exponent vector $(2,3,4,5)$ the complete reduction modulo $3$ is
$$
\chi_Q(x)\equiv x^2(x-1)(x-2)^6
(x^5+x^4+2x^2+2x+1)\pmod3.
$$
The final polynomial evaluates to $1$ at each of $0,1,2$, so it has no linear factor and the quotient cannot have all integer roots. This certifies nonintegrality without approximating an eigenvalue. The permutation of any two exponents permutes the support types, so the certificate applies to every permutation of the named tuple and to all tuples of residues $(0,1,2,2)$.

The other two obstructed unordered mod-three classes have reductions
$$
\begin{aligned}
(1,1,2,2):\quad &x^3(x-1)(x-2)^2
(x^8+2x^7+x^6+2x^5+x^4+2x^3+1),\\
(1,2,2,2):\quad &x^2(x^{12}+2x^9+2x^6+x^3+1).
\end{aligned}
$$
Neither residual has a root in $\mathbb F_3$. Thus these three unordered classes, with permutation multiplicities $12,6,4$, cover $22$ ordered classes out of $81$.

## Further congruence coverage

Exhaustive exact splitting tests on the unordered residue multisets give:

| Prime $q$ | Unordered failing multisets | Ordered classes failing to split | Ordered classes not excluded by this test |
|---:|---:|---:|---:|
| 2 | 2 | 5 | 11 |
| 3 | 3 | 22 | 59 |
| 5 | 50 | 471 | 154 |
| 7 | 170 | 2081 | 320 |
| 11 | 916 | 13788 | 853 |
| 13 | 1697 | 27346 | 1215 |

For each multiset of four residues, compute the integer quotient with those representative residues, compute its monic characteristic polynomial by the trace recursion below, reduce modulo $q$, and repeatedly divide out $x-r$ for each $r\in\mathbb F_q$. A residual of positive degree is a certificate of nonintegrality. Each multiset contributes its permutation multiplicity $4!/\prod_r m_r!$ to the ordered count. This is a finite exact computation, not a theorem that any unexcluded class is integral.

By the Chinese remainder theorem, the number of ordered quadruples modulo $30030=2\cdot3\cdot5\cdot7\cdot11\cdot13$ not excluded by any one of these six splitting tests is the product $11\cdot59\cdot154\cdot320\cdot853\cdot1215=33,146,731,094,400$. Hence the union of the six exact obstructions has $813,211,716,509,715,600$ ordered residue classes. Every positive quadruple in the union is certified Laplacian nonintegral; the other $33,146,731,094,400$ classes remain undecided by these tests. The same periodic proportion applies to the limiting fraction of ordered positive exponent quadruples in expanding rectangular boxes.

## Reproduction and independent check

The standard-library script [check_four_prime_congruence.py](../scripts/check_four_prime_congruence.py) builds $Q$ directly. For an integer matrix $Q$, set $B_0=I$, then $c_k=-\operatorname{tr}(QB_{k-1})/k$ and $B_k=QB_{k-1}+c_k I$, giving $\chi_Q=x^{14}+c_1x^{13}+\cdots+c_{14}$. The script checks exact divisibility at each step and zero Cayley–Hamilton residual. It reconstructs the quotient rows from all $358$ literal ideals of the named instance (239 nonisolated complement vertices, 119 isolated), checking all 239 nonisolated rows against their support class. At each of 15 integer evaluation points $x=-7,\ldots,7$, it also computes $\det(xI-Q)$ by fraction-free Bareiss elimination and compares the value against the characteristic polynomial. Fifteen distinct values determine the degree-fourteen polynomial.

An independent reader used a different, division-free signed-subset determinant-polynomial recursion (not the trace method) and independently recomputed the named characteristic polynomial, all three mod-three residuals, and the complete unordered-residue tests modulo 2, 3, 5, 7, 11 and 13. The counts and factors agree exactly. This verifies the finite certificate and its spectral interpretation. Run:

~~~sh
python3 scripts/check_four_prime_congruence.py
~~~

The result settles the specific remaining case named in the public collaboration notes and provides a much larger congruence family. It does not settle the entire four-prime classification, claim worldwide priority, or constitute Lean verification. No unpublished source manuscript, private correspondence, or focused three-prime paper content is reproduced.
