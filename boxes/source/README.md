# Swedish misère Dots-and-Boxes reproduction

Run `python3 -BS verify.py` in this directory using Python 3 with assertions enabled. No external packages or downloads are required. Compare against [verified.log](verified.log).

- [swedish.py](swedish.py) proves the small score table and checks the reserve induction inequalities. It also computes all outcomes through length 28 and checks all partitions through 25 boxes, including early scoring moves.
- [universal.py](universal.py) checks the response inequalities for A ≥ 2 in Section 4 of the accompanying article. The reduction to finitely many parameter representatives is proved there. The verifier groups attacks using the largest possible cost in the second reserve.
- [path.py](path.py) generates a line whose moves have unrestricted optimal values. Run `python3 -BS path.py 27` to print a game. The default run tests positions reached on rows through length 400 and compares every visited position through length 28 to direct minimax.
- [edges.py](edges.py) represents all vertical lines by a bit mask and checks the length-based recursion against direct physical minimax for all positions through length 15. The perimeter starts drawn.

The mathematical proof is in the accompanying article, *A period of ten in Swedish misère Dots-and-Boxes*. The finite table and response inequalities support the induction. The physical game checks test conventions and sample cases.
