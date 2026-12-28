# Two repetition statistics in the Chvátal-Sankoff upper bound

## Result and motivation

Let $L_n$ be the length of a longest common subsequence of two independent uniform length-$n$ words over an alphabet of size $k$. Write $\gamma_k=\lim_n\mathbb E L_n/n$, which exists by superadditivity. We obtain the strict upper bounds in replay.log. All numerical certificates for this section are supplied in the full archive. There is no dependency on a pre-existing spectral witness.

A path sum may overcount in ways that depend on repetitions. To exploit this, charge a factor $a$ for repeating the previous input letter and $b$ for repeating the letter two positions back. Apply both charges when both equalities hold. Do this on **both** words. Padded histories mean the expected log charge is exactly $2n\log(ab)/k$. Overlapping comparisons require no independence from each other or from $L_n$. The method keeps the single-step construction of Kirschenman and the reduced automaton of Sonny, with one essential change to forgotten letters. The separate four-letter flow is not used here.

For parameters $0<z,\lambda<1$ and $a,b\ge1$, assume $z(k-1+ab)\le1$. Give D and R factor $z$ and M factor $z^2/\lambda$, in each case multiplied by the repetition charges on every letter consumed. Let $P$ denote the sum of these weighted transitions between canonical states. If $PV\le V$ for some strictly positive vector, then

$$
 \gamma_k\ \le\ \frac{2\log(kz)+(2/k)\log(ab)}{\log\lambda}.
$$

## Canonical paths

Write $F(i,j)$ for the exact LCS table on words padded with $h$ copies of letter 0 at the beginning of both. A common initial letter can always be matched first by exchanging the first matched pair if needed. Thus padding adds $h$ to the unpadded answer. At $(h,h)$ the stored differences of each boundary are all one. Use $h=\max(h_x,h_y)$ for padding, with $h_x$ letters on X and $h_y$ on Y.

Trace back, preferring up on a tie, then left, then diagonal. Stop at $(h,h)$. The path cannot pass a padding boundary because $F(h,j)=h$ for $j\ge h$, $F(i,h)=h$ for $i\ge h$, and decreasing a coordinate below $h$ would give a value below $h$. Drop the initial skips of this backward walk up to its first match. If there is no match beyond the padding, use the empty path. Reverse the retained steps. A D step consumes X, an R step consumes Y and an M step consumes the same letter on both. A level consists of zero or more R, then zero or more D, then M. Indeed a D followed by an R at the same level would give a tie above the R endpoint by monotonicity, contradicting the priority. At every R endpoint the true value immediately above is strictly smaller. On M both adjacent single-coordinate extensions must be at the old level.

## Truncated boundaries and masks

Store the last $h_x$ and $h_y$ letters of X and Y respectively and the corresponding $h_x+1$ and $h_y+1$ values in the current column and row. Normalize endpoints to zero by subtracting the current level. To extend across a new opposite letter, carry the oldest array value unchanged. At each later index take the old predecessor plus one for equality, and the maximum of the old current value and the new predecessor otherwise. This is the ordinary LCS recurrence with a lower boundary at the oldest index. The output is at most the corresponding true table, by monotonicity and induction. Both old and new adjacent differences lie in $\{0,1\}$, as follows by the recurrence. At an extension, each value is between its old value and its old value plus one. The newest endpoint therefore cannot decrease.

For D, extend the row, requiring its endpoint to remain zero. Shift X and the column and append the new letter and level. For R, extend the column, requiring zero at the end and a strictly negative penultimate value. Shift Y and the row and append the letter and level. For M, take both side extensions, each ending at zero, shift both and append the common letter with new level one. Subtract the new endpoint from both arrays. At each true canonical step these tests pass by the lower bounds on the side arrays, monotonicity at their endpoints and the up-priority test. The stored endpoint is exact by induction. Shifted interiors remain lower bounds.

For any arm, a letter is blocked when some stored occurrence has preceding value equal to the endpoint. This is exactly the test that an extension by that letter would raise the level. A matching predecessor of value zero attains one, while a maximum can only propagate such a gain. In particular only occurrences after the last 1 increment matter.

At the start of each plateau reset the two exclusion sets V and U. The notation V here refers to a mask in the program, separate from the positive vector in the theorem. V collects row blocks and R letters, forbidding subsequent D and M. Once D begins, U also collects column blocks at and after that change and all D letters. R is then disabled. The current column block always applies to M. The following facts justify these restrictions.

- A row block already has a true prefix attaining the plateau value before the stored Y occurrence. A later matching X letter on the same plateau could increase the value too early. If this X letter belongs to the final M, the increase would be possible even before its final Y letter. Both contradict canonicity. The column statement is symmetric.
- An R letter has the plateau value immediately before it. Pairing it with a later D or M would give that same contradiction. A D letter similarly rules out its use in the next M.
- The diagonal letter at the end of the plateau is available throughout. Thus a state with all letters excluded by the union of V, U and the current column block can be discarded. Immediately after an M both arms have final increment one and both masks reset, so no final match is lost.

These are exactly the guards and the post-transition closure in check.cpp. The finite checks require only that every canonical path survives. Additional accepted paths only enlarge the upper sum.

## Reduction and enumeration

Positions in an initial string of 1 increments can be forgotten **except the newest two positions on each arm**. Always keep these two letters for calculating weights, even on the padded start. A discarded letter only moves toward older positions, so it will never be needed for weights. In an extension the new values at the erased positions equal their old ones regardless of letters, by induction from the oldest slot. They do not trigger a block. A surviving forgotten position stays inside a leading run of 1 increments after any shift. In a D phase U can absorb V because both forbid M, V only grows before M, and U remains nonempty. The V mask itself is retained for D tests.

For the four-letter variant alone, before encoding any node, look at the first two increments in the X column. If they are $01$, replace them by $11$ by lowering just the oldest stored value by one. This preserves every lower-bound invariant, the exact endpoint and the unit-step property. It also leaves the newest two letters intact. The lowered value participates only in later lower-bound recurrences and tests. In particular the extra information can be discarded at each successive transition without needing a true table whose boundary equals this lowered boundary. The oldest letter is now eligible for the leading-ones reduction. Equivalently the seven-letter X window uses its extra oldest zero increment only if the following increment is also zero. The two other cases beginning in 1 are unchanged. This applies only to k = 4. The other alphabets have no such modification.

Simultaneous letter renaming preserves all checks. Assign live letters by first appearance in X then Y, ignoring the forgotten slots. Assign remaining letters in V first, then the remaining ones in U. Any still unnamed letters are indistinguishable until drawn. When U is nonempty it contains V, so these categories determine the orbit. Iterate over **every** letter, including those leading to coincident successor orbits. Thus transition multiplicities are preserved. The rooted graph is enumerated breadth first, interleaving D then R in letter order, then enumerating M in letter order. The vector format is one unsigned little-endian 32-bit integer in that order per reached state, starting at the padded root. The checker stores the full canonical key and checks equality in its hash table. It checks exact length and does not trust a supplied edge list.

The search implementation uses incremental carries and packed windows. The separate checker uses explicit arrays of individual DP values and an erased-letter sentinel. The solver is not trusted. A second human or external verifier has not reviewed this work.

## Repetition factors and suffix restoration

For every string $W=w_1\ldots w_m$ let $w_{-1}=w_0=0$ and

$$G(W)=\prod_{i=1}^m a^{[w_i=w_{i-1}]} b^{[w_i=w_{i-2}]}.$$

This charges the first letter twice if it equals the padding symbol. Each comparison has probability $1/k$ under an independent uniform word, including either padding comparison. A match consumes one letter from each word, so its factor is the product of two single-letter charges. A skip consumes only one. If $V$ is a positive supervector, the sum of all path weights from the start of length at most $2n$ steps is at most $(2n+1)V_0/\min V$, by iteration. The canonical paths and their letters are included with multiplicity. In particular two input prefixes giving the same orbit sequence still have their own letter-labelled contributions.

For any retained prefix, sum the multiplier $z$ times its incremental charge over all possible next letters. If the two last symbols coincide the sum is $z(k-1+ab)$. Otherwise it is $z(k-2+a+b)$, bounded by the former because $(a-1)(b-1)\ge0$. Both are at most one. By induction the total weight of every possible omitted suffix of any one prescribed length is at most one. Given a canonical path, each of the two omitted lengths is fixed by $n$ and the consumed lengths. Their suffix sums multiply, and restricting to completions giving the path can only reduce them. Paths with no retained match use the empty prefix. Consequently

$$(kz)^{2n}\mathbb E[\lambda^{-L_n}G(X)G(Y)]\ \le\ (2n+1)V_0/\min V.$$

Taking logarithms and applying Jensen bounds $2n\log(kz)-\mathbb E[L_n]\log\lambda+2n\log(ab)/k$ by a term of order $\log n$. Divide by $n$ and use $\log\lambda<0$ to obtain the stated upper bound. The suffix calculation is essential because the tilted prefix weight need not be an upper bound for an individual completion before including the powers of z.

## Integer checks

In accepted.tsv each whitespace-separated row gives $k,h_x,h_y,Z,T,U,L,N,E_s,E_m,s_{\min}$. Set $Q=10^5$, $B=10^9$, $z=Z/Q$, $a=T/100$, $b=U/100$, $\lambda=L/B$. The last four entries are state count, counts of skip and match edges with multiplicity and minimum scaled residual.

For a consumed letter $c$ on a window $x$ put $J_x(c)=(T\text{ if last equals }c\text{ else }100)(U\text{ if penultimate equals }c\text{ else }100)$. For a skip use integer factor $10^4 J_x$ on the affected window. For a match use $J_xJ_y$. Both represent the corresponding weight correction times $10^8$. Let $A_i,M_i$ sum vector values at all skip and match successors respectively, each multiplied by its integer factor. Check every reached state for

$$Q^2 L\,10^8 V_i - Z Q L A_i - Z^2 B M_i \ge 0.$$

The verifier enforces $kZ<Q$, $L\le3\cdot10^8$, $T,U\in[100,130]$, $0<V_i\le10^9$ and $3\le k\le12$. Since there are at most $2k$ skips and $k$ matches, the three nonnegative terms are at most $3\cdot10^{35}$, $1.014\cdot10^{36}$ and $2.8561\cdot10^{36}/k$. Their sum is less than $2^{127}-1$. The canonical key needs $1+5(h_x+h_y)+2k\le95$ bits. The table index is 32-bit with a checked maximum of 100 million states.

To enclose a log reduce its argument by powers of two to $1\le x\le2$. For $u=(x-1)/(x+1)$ the first 32 terms of $2\sum_{j\ge0}u^{2j+1}/(2j+1)$ give a lower bound. Add $2u^{65}/(65(1-u^2))$ for an upper bound. The verifier uses exact rational arithmetic for the powers, handles negative binary exponents and divides two negative intervals with the correct endpoint order.

## Reproduction

The full archive uses the vectors directly. The seed archive uses generate.py with the indicated alphabet sizes. The optional floating-point solver uses grouped unused letters only for searching. The checker enumerates each individual letter in a fresh graph. The generator normalizes by the root, rounds at scale $10^{14}$, then rounds to scale $10^9$ in generate.py. A fresh vector can differ by rounding across platforms. Its exact residual must be nonnegative for the archived rational parameters. No floating-point comparison enters the certificate. The aggregate compressed edge count printed by the solver is not the edge count of the checker.


## Additional tests

short.py independently computes full LCS tables for all small input pairs in the listed test cases. It groups them by the entire retained labelled path and checks the suffix mass inequality with rational numbers for each group. These are small test windows. tiny.py constructs two other graphs at window size three by minimizing over every alphabet permutation. Using a deterministic synthetic vector and rational test parameters, it compares both edge counts, vertex count and minimum scaled slack with check.cpp. These diagnostics complement the covering proof. They do not imply it for unbounded word lengths.

## Optional second full four-letter check

The full edition supports an additional check from the root.

```sh
python3 -B -I -S -O -W error primary/dual.py
```

This rebuilds the packed graph from generate4.cpp and uses alternate4.cpp to check the fixed rational parameters. No floating-point iteration is called. The graph builder uses bit carries and groups unused symbols, whereas check.cpp scans integer boundaries and enumerates every letter. The two paths share the proposed mathematics and BFS convention. They are not independent external reviews.

A group of unused symbols has a single representative and multiplicity from one to three, since at least one of the four symbols is live. A group with multiplicity greater than one has no lag coincidences. The packed tag is $i+3j$ for a single transition with $i$ first-lag and $j$ second-lag coincidences, and $7+m$ for multiplicity $m>1$. The alternate calculation uses $z=37/250$ and scales its residual by $400^2$ for direct comparison. It checks the two edge totals with multiplicity and the minimum residual against accepted.tsv. The grouped graph itself has 526,235,237 edges before expanding multiplicities. Allow about 7 GiB of available RAM for this optional pass.

## Four-letter calculation

The two checks on the archived vector give the same 81,207,859 states, 330,097,927 skips, 197,144,181 matches and minimum scaled slack of 1371554574530240000000000000. The second raw output is in alternate4.log. The scaled quantity is defined above and is not itself a change in the LCS constant. The parameters are

$$
 z=37/250,\qquad a=113/100,\qquad b=107/100,\qquad \lambda=244322703/10^9 .
$$

Here $z(3+ab)=0.6229468<1$. Substituting gives

$$
\gamma_4\le\frac{2\log(74/125)+\tfrac12\log(12091/10000)}{\log(244322703/10^9)}
<0.676635618136.
$$

The interval reported by the exact checker encloses the quotient, not the constant itself. No imported large witness is used in this computation.
