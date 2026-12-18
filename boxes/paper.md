# Swedish misère Dots-and-Boxes rows repeat every ten boxes

Take a single row of n boxes whose outer boundary is already drawn, and let the player with fewer boxes win. For every n ≥ 22 the optimal margin depends only on the last digit of n, even when players may cut anywhere in the row. The proof is computer-assisted. It combines an induction with a finite set of machine-checked inequalities.

## The rules and the result

A move draws any missing interior edge. A player who closes one or two boxes takes them and must move again if possible. Otherwise the turn passes. The margin is the other player's box count minus the first player's count, so positive margins favor the first player.

**Theorem 1.** For every row of n ≥ 22 boxes the optimal margin depends only on n modulo ten.

| Last digit of n | Margin | Result for First |
|---|---:|---|
| 0, 2, 4, 6, 8 | 0 | Draw |
| 3, 5 | −1 | Loss by one |
| 7, 9 | +1 | Win by one by cutting off two |
| 1 | +1 | Win by one by cutting off three |

This is the first of two conjectures of [Collette, Demaine, Demaine and Langerman, §4](https://erikdemaine.org/papers/DotsBoxes_GONC4/paper.pdf#page=4), who computed the pattern and reported a proof for a restricted game. [Nowakowski's problem C1](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=22) records the unrestricted question. Their second conjecture, on optimal play with small cuts, is Theorem 2 below.

## A game at 27 boxes

At n = 27 First cuts off two, Second cuts two more, then First takes one box and cuts off two. Second trims the remaining 20 down to 6, taking 14 boxes, and splits that 6 in half. First must take the last 12 boxes and finishes with 13 against 14. The section on small cuts shows that this line is optimal.

Every cut here separates a short piece. The puzzle is that nothing forces this. A player can split a long row into two long pieces, and a proof must price every such move before it can recommend small cuts.

## Tracking the score and a reserve of length

Record a position by the lengths of its strips. A score parameter s tracks the margin. A reserve d measures the length still available for replies and is positive exactly when some strip has length at least eight. Each non-scoring split lowers s by a fixed amount Δ. It can cost up to Δ + 1 of the reserve, but only Δ − 1 when its smaller part is at most four.

In the induction step, answer any attacking split with a small cut. The base case can require a trim first. Over the two moves the reserve falls by no more than s does, and a long strip remains for the next reply. Counting the pieces of length 4, 6 and 8 fixes which small cut lands on a certified loss by one. The certified scores sit near a center that advances by ten per step in a single strip, which gives the period.

## From edges to lengths

Represent the unfinished board by the lengths of its strips between consecutive drawn lines. Every length is at least two, because a singleton is immediately scored. Write V for the future margin from the mover's perspective, excluding boxes already taken.

- A cut into two lengths at least two passes the turn and is worth −V of the child.
- Trimming a singleton costs one and retains the turn, for a value of V of the child minus one.
- The only move in a 2 takes both boxes and retains the turn.

Lengths 2 and 3 permit only scoring. Call them inert and let q be their total mass. Lengths x ≥ 4 are active.

**Lemma 1.** Inert pieces can be left alone until no active piece remains.

*Proof.* Temporarily prohibit inert moves during active play. With the active lengths fixed, the restricted value as a function of q changes by at most one per unit. Indeed, the terminal value is −q, and each active move adds a fixed amount to q, possibly reverses perspective, and charges a fixed cost. These operations and taking a maximum preserve the bound. The same recursion can be defined for every nonnegative integer q, realizable by strips or not. Taking r inert boxes early therefore yields at most V(q − r) − r ≤ V(q). Induction on the number of undrawn edges restores those moves without changing the value, including taking one box from a 3. The lemma concerns the value, so a player may still have equally good scoring moves. ∎

For the active lengths define

```text
s = Σ(x − 6) − q
d = Σ max(0, x − 7)
h = min(6, largest active length)
a = number of lengths equal to 4.
```

Write Δ for the decrease in s. Direct subtraction gives the whole move table.

| Active move | Δ | Maximum loss of d | Change in a |
|---|---:|---:|---|
| Trim | 1 | 1 | −1, 0, 1 |
| Split 4 into 2 + 2 | 2 | 0 | −1 |
| Cut 2 from a length ≥ 5 | 4 | 2 | 0, 1 |
| Both parts at least 3 | 6 | 7 | 0, 1, 2 |

For example, cutting a 2 from a 10 creates an 8 and two inert boxes, dropping s from 4 to 0. For any non-scoring split the loss of d is at most Δ + 1, and at most Δ − 1 when the smaller part is at most four. Both follow by subtracting the two child excesses above seven from the parent excess.

## Bounding the margin by one

**Lemma 2.** With no active lengths, V = −q. With active lengths and s ≤ 6,

```text
V = 2(h − 3) − s.
```

*Proof.* Induct on remaining edges. A trim decreases s by one and costs one, so it cannot improve the expression. It attains the expression if h stays fixed, so trim a length above six, or trim another piece while preserving a longest one. If neither choice exists there is a single active length 4, 5 or 6. Splitting it into two inert pieces leaves the opponent all remaining boxes and attains the expression. A trim exhausting the active lengths does no better.

A split retaining active pieces of capped maximum h′ is worth s − Δ − 2(h′ − 3). It suffices that

```text
2s ≤ 2(h + h′ − 6) + Δ.
```

This holds for s ≤ 0. If s > 0 there is a length above six, so h = 6. For Δ ≥ 4 the right side is at least 12. For Δ = 2 the same long piece remains, so h′ = 6. ∎

For the next seven values of s the exact margins are

| Number a of fours | s = 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | −1 | −2 | −1 | 0 | 1 | 2 | 1 |
| 1 | −1 | 0 | 1 | 2 | 1 | 0 | 1 |
| ≥ 2 | −1 | 0 | 1 | 0 | 1 | 0 | 1 |

Every child has positive s, so it has an active length at least seven. For an upper bound allow every change in the move table, even if a move is absent on the actual board. For a lower bound, some length ≥ 7 permits a trim or a cut at 2 or 3. The cut at 3 might create a 4, so use the worse of its two possible values. Also allow trimming and splitting a 4 when present. The [table checker](source/swedish.py) verifies equality of the bounds in each column, distinguishing a = 2 from a ≥ 3 when a can drop by one.

**Lemma 3.** For s ≥ 14 put e = s modulo 2.

- If d ≥ s − 11, then V ≥ −e.
- If d ≥ s − 10, then V ≤ e, except that at s = 14 and a = 0 the bound is V ≤ 2.

*Proof.* Prove both together by induction on s. For the upper bound, a trim leaves the next upper threshold intact and costs one. A split spends at most Δ + 1 of d, so its child meets the lower threshold, and that lower bound is negated. Use the exact table for any child below 14.

For the lower bound the following choices suffice.

- At 14, 15, 17 and 19, trim a length at least seven.
- At 16 the reserve gives a length ≥ 8. With no fours cut 3 from it, reaching s = 10 with no four. With a four cut 2, reaching s = 12 with a four. Both children have value zero.
- At 18 cut 4 from a length ≥ 8. The child has s = 12 with at least one four.
- At s ≥ 20 cut 2 from a length ≥ 8. The child has the same parity and meets the upper threshold because s falls by four and d by at most two.

The [same checker](source/swedish.py) verifies the elementary comparisons through s = 23. For s ≥ 22 the children have s ≥ 16, all exceptional rows have disappeared, and the comparisons repeat every two units with the same linear reserve inequalities. ∎

Initially s = n − 6 and d = n − 7 for n ≥ 22. Thus the even rows draw and the odd margins are ±1, since the total number of boxes is odd.

## Certifying a loss by one

The sign on odd rows needs a second argument. The certificate need only recognize enough losing positions to survive every opposing split. Let b and c count lengths 6 and 8. Let the second reserve F be the sum of max(0, x − 11) over active lengths. Fix an integer k ≥ 1 and compute

```text
A = k − a
z = A − b − 1
M(z,c) = max(0, z − c, ceil(z/3))
C = 8k + 7 + max(0, A + 2) + M(z,c)
i = s − C
f(−1) = 0,    f(0) = 1,    f(1) = 4.
```

The quantity C is a center for possible losing scores. If a = b = c = 0 it is simply 10k + 8. Its dependence on short lengths lets the proof follow cuts that create new pieces.

**Lemma 4.** Suppose s is odd, |i| ≤ 1 and d ≥ s − 10. If A ≥ 2, require also F ≥ 9k − 6a + f(i). Then V = −1.

*Proof.* Lemma 3 gives the lower bound. For the upper bound induct on k. A scoring move in an active piece trims one box. It preserves the upper threshold on d and costs a point, so the even upper bound gives at most −1, except at s = 15, handled below. Lemma 1 covers inert moves.

For k ≥ 2 consider an arbitrary non-scoring split, the attack, decreasing s by p. Answer with a split decreasing s by w whose smaller part is at most four. The total loss of d is at most (p + 1) + (w − 1), which restores the reserve requirement for the two-move child. If that child satisfies the certificate at k − 1, the original mover faces a loss by one.

### The base case k = 1

The certified cases are s = 15 with a ≥ 2, s = 17 with a ≤ 2, and s = 19 with a = 0.

At 15 with a ≥ 2 a trim leaves at least one four, so the upper bound at 14 is zero. Any split reaches 13, 11 or 9 and leaves the next player +1, because the split reaching 9 leaves a four.

We also need the opposite guarantee at 15 when a ≤ 1 and d ≥ 4. With no four, cut 3 from a length ≥ 8 to reach 9 without a four. With one four, first trim it to a 3, then cut 3 from a length ≥ 8 to reach 8 without a four. Accounting for the trim, either plan guarantees at least +1.

From 17 with a ≤ 2 every split reaches 13, 11 or the favorable 15 just proved. From 19 with a = 0 a split can reach only 13 or 15, the latter with at most one four. Whenever the attack reaches 15 the residual d is at least four.

### Replies when k ≥ 2 and A ≤ 1

Let j be the change in a from the attack. At index k − 1 the new A′ = A − 1 − j is at most one, and both M terms vanish. The new score exceeds its center by

```text
L = 8 − p + i + max(0, A + 2) − max(0, A′ + 2).
```

For p = 2, 4 and 6 the respective ranges are 5–7, 3–7 and 2–6. In the last case, if the positive parts agree, then A ≤ −2 and the original center is odd, forcing i = 0.

- At L = 2 we have A′ ≤ 0, so there is at least one four. Split it. The distance drops by two or three.
- At L = 3, 4 or 5 cut 2 from a length ≥ 7. The distance drops by four.
- At L = 6 cut 3 from a length ≥ 7. The distance drops by five or six.
- At L = 7 cut 3 from a length ≥ 8. The distance drops by six.

Positive s after the attack ensures a length ≥ 7. At L = 7 the new s is at least 8(k − 1) + 14, so d ≥ s − 11 > 0 and a length ≥ 8 exists. Each reply leaves A at most one and the score within one of the new center. No condition on F is needed.

### Replies when k ≥ 2 and A ≥ 2

Now F ≥ 3k + 6A ≥ 18. A split costs at most 11 of F, by the same excess calculation used for d, so a length ≥ 12 survives the attack. Permit replies in one such length or in any present 4, 6 or 8. The reply cuts at 2, 3 or 4.

Let r be the net change in a over both moves. At index k − 1 set A₂ = A − 1 − r and recompute C₂ from the new counts. Set j = s − p − w − C₂. The [finite verifier](source/universal.py) establishes that every attack admits a reply with

```text
|j| ≤ 1
when A₂ ≥ 2, total F loss ≤ 9 + 6r + f(i) − f(j).
```

The second inequality is the difference between the old and new required reserves, so the child meets the induction hypotheses.

### Why a finite check covers unbounded positions

The verifier loops over representatives. For each it tests every attack type and both possible classes of surviving long piece, and accepts only after finding an allowed reply in every case. Five reductions make the list finite.

1. **Long lengths.** For attacks on lengths above 22, cap both daughter lengths at 11 and use their sum as the parent. At least one becomes 11. The changes to a, b, c, the loss p and the exact loss of F are preserved. The latter is the smaller of 11 and the smaller daughter. Group attacks with identical source category, count changes and p, retaining the largest F cost. For replies, test length 12 separately. Length 16 bounds every length ≥ 13, since all three cuts leave an untracked length ≥ 9 and cost at most as much as at 16.
2. **Availability.** With A fixed, the term 8k cancels from the comparison except for a constant eight. It suffices to distinguish one initial four when the attack splits a four and zero otherwise. Fewer available fours can only remove replies. For b and c, counts zero, one and at least two distinguish all availability after an attack.
3. **Ranges.** Each move changes a + b and c by between −1 and 2. The final z₂ therefore lies between z − 5 and z + 1, c₂ between c − 2 and c + 4, and A₂ between A − 5 and A + 1. The reductions must preserve availability, initial center parity, changes to both variable terms of C and the test A₂ ≥ 2.
4. **Reducing z.** For z below −1 replace b by A, giving z = −1. Both M values remain zero and b remains at least two. For z ≥ 30 reduce z and A together by six, keeping b fixed. When c ≥ 6 also reduce c by four. Both nonconstant terms of M drop by two, before and after the two moves, and both M values drop by two. When c < 6 leave it unchanged. Then z − c dominates throughout because reduced z₂ ≥ 19 and c₂ ≤ 9, so both M values drop by six. In either case both positive parts involving A drop by six. This preserves the required comparisons. Repeat until −1 ≤ z ≤ 29.
5. **Reducing b and c.** With z fixed, while b ≥ 9 subtract two from b and A. Both positive parts decrease by two, both versions of A₂ are at least two and availability is preserved. Cap c at 24. If changed, the reduced c₂ is at least 22 and z₂ ≤ 30, so zero or the ceiling term already dominates in both M values.

This leaves b from 0 to 8 and c from 0 to 24. Set A = z + b + 1, discard A < 2 and take the allowed i values according to the parity of C. The check covers 10,415 representatives and 346,882 reply tests. With the other cases this completes Lemma 4. ∎

## Reading off the period

Consider a single active strip of length x and inert mass q, with s = x − 6 − q ≥ 16. Then d = s + q − 1, F = s + q − 5 and a = b = c = 0, so the centers are 10k + 8.

For s = 10k + 7 or 10k + 9 with k ≥ 1, the reserve conditions hold even at q = 0, and Lemma 4 gives −1. At s = 10k + 11 or 10k + 13 cut off two, decreasing s by four. At s = 10k + 15 cut off three, decreasing s by six. These choices reach a certified loss, so Lemma 3 gives exactly +1. Even s gives zero. Taking x = n and q = 0 proves Theorem 1.

## Short rows and play with small cuts

### Short rows and the exact period

The margins for n = 2 through 21, in order, are

```text
−2, −3, 4, 5, 6, 5, 4, 3, 2, 1, 0, −1, −2, −1, 0, 1, 2, 1, 2, 1.
```

They follow from the exact recurrence on strip lengths, evaluated by [direct minimax](source/swedish.py).

The least period is ten. A smaller period would give a proper divisor of ten by the repeated pattern. Periods one and five fail by parity, and two fails because both odd signs occur. The conjecture starts the displayed block at 22. The margin at 21 is +1, which agrees with the value at 31, while the margin at 20 is +2 and the margin at 30 is zero. The earliest start of the periodic tail is therefore 21.

### Optimal play with small cuts

**Theorem 2.** For each n ≥ 2 there exists an optimal play in which the smaller piece at each cut has length 1, 2, 3 or 4. A cut separating a 4 is used only when no 4 already exists. Each move along this line has its optimal value against unrestricted opposition.

*Proof.* Use a single main strip x and inert mass q, with one short detour allowing an extra 4. With no extra 4 and s ≥ 20, cut at 3 if s ends in 5 and at 2 otherwise. The previous section shows the parent and child margins are negatives of each other. Below 20 use this table. The child value is from the child's perspective, and a cut at 1 keeps the turn and costs one.

| s | V | Cut at | Child V |
|---|---:|---:|---:|
| 19, 17 | −1 | 2 | +1 |
| 18 | 0 | 4 | 0 |
| 16 | 0 | 3 | 0 |
| 15 | +1 | 1 | +2 |
| 14 | +2 | 3 | −2 |
| 13 | +1 | 1 | +2 |
| 12 | +2 | 2 | −2 |
| 11 | +1 | 2 | −1 |
| 10 | 0 | 2 | 0 |
| 9 | −1 | 2 | +1 |
| 8, 7 | −2, −1 | 1 | −1, 0 |

At 14 the displayed move attains the upper bound of two. At 18 the cut introduces the only extra four, giving s = 12 with one four. Cut 2 from the main strip to get s = 8 with one four, then split the four into two twos to reach s = 6. All three values are zero.

At s ≤ 6 trim the main strip until x ≤ 6. While x > 6 this preserves h, so the point cost exactly matches the increase in continuation value. At x = 4, 5 or 6 split as evenly as possible, leaving only inert pieces, and collect them in any order. Starts of length two or three require only this final cleanup. Every step has the unrestricted optimal value. ∎

Theorem 2 is an existence claim about one line of play. A strategy after arbitrary deviations can encounter positions outside this table.

## Reproducing the checks

From the article's directory run

```sh
python3 -BS source/verify.py
python3 -BS source/path.py 27
```

The [driver](source/verify.py) uses the Python standard library with assertions enabled. The [verification transcript](source/verified.log) includes the finite proof checks, direct minimax on 1,958 partitions through 25 boxes, and the [optimal line generator](source/path.py) checked through length 400. Each position visited on those lines through length 28 is compared against unrestricted minimax. A separate [edge-mask calculation](source/edges.py) compares all 32,766 physical positions of lengths 2 through 15 with the strip evaluator.

These runs are supporting checks. The unbounded result follows from the reserve induction and the finite inequalities.

## Scope

The result concerns one Swedish row with the perimeter drawn. In [Jandhyala's study of narrow misère play](https://hexagonmath.org/2612.03853v1) players also choose the perimeter edges, which changes the game. The present result gives no formula for that opening or for rectangles with multiple rows.
