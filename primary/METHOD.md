# Repetition weights and deliberate boundary truncation

## A general version of the suffix argument

Suppose each word retains its most recent $d$ letters, including deterministic initial padding. Give the next symbol $c$ the extra factor

$$
J(c)=\prod_{j=1}^d a_j^{[c=w_{i-j}]},\qquad a_j\ge 1.
$$

Let $A=\prod_j a_j$. The sufficient suffix condition is $z(k-1+A)\le 1$. To prove it, group lags by the symbol they refer to. Each occupied symbol contributes the product of its group's factors to the unscaled sum over $c$. Each unoccupied symbol contributes one. Combining two products $u,v\ge1$ into $uv$ and freeing one symbol increases the sum by $(u-1)(v-1)$. Its maximum is therefore $k-1+A$, attained at a constant history. The condition is also necessary for a uniform one-letter sum bound of one on histories that include the constant start. It need not be necessary for other ways of restoring suffixes.

The log charge per input letter has mean $\log(A)/k$. All comparisons involve one new uniform input and a symbol determined before that input. In particular the charge can be evaluated for the two whole random words before the LCS path is selected. There is no assumption that the letters selected for M are unbiased. With a positive path supervector and the same covering conditions as in PROOF.md this gives

$$\gamma_k\le \frac{2\log(kz)+(2/k)\log A}{\log\lambda}.$$

The archived direct certificates use $d=2$. Higher-lag trial results do not enter any proof. For factors below one the grouping monotonicity need not hold as stated.

## Lowering one end of a boundary

A truncated array $u_0,\ldots,u_h$ consists of lower bounds with exact right endpoint and increments in $\{0,1\}$. Replacing $u_0$ by $u_1-1$ satisfies both invariants because $u_1-u_0\le1$. Subsequent truncated LCS extensions preserve the inequality with the true table. For a canonical R the strict inequality at the penultimate slot remains valid under further lowering. For a skip or side extension whose true endpoint stays fixed, the approximate endpoint is bounded below by its previous exact value and above by the true one. In an M transition the two side endpoints are exact before appending the new level.

Thus a deterministic rule on the stored state can selectively forget the oldest position by changing its leading difference to one and discarding the letter, provided this letter is outside the charged history. In the special rule used for four letters, the first two increments $01$ become $11$. The update changes neither $u_1$ nor $u_2$. The changed symbol cannot have served as a current block, since its preceding value was strictly below the endpoint. Both retained repetition letters and all already acquired masks survive. For the implementation, check the oldest-entry assignment in encode and bit 1 of the X increments in reduce. Bit 0 denotes the oldest increment.

This is a one-sided coverage argument. Deliberately weaker lower bounds may admit extra paths. Every path used for the proof still has to be present and the supervector inequality must be verified on the resulting enlarged transition set. There is no claim that a smaller graph with a different deletion rule automatically has the same spectral bound.

## Numerical diagnostics on four letters

The symmetric six-by-six search with charges 1.13 and 1.07 at z = 0.148 gave a floating estimate of about 0.677651. Separate trials with three and four lags gave about 0.677583 and 0.677606. These were screening runs with different parameters. They establish neither bounds nor optimality, and they do not isolate a causal effect of the lag count. Selective storage of the extra X entry was tested at the same two charges and z as the first trial. Only exact checks in the certificate ledger should be used for a claim.
