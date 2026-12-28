# Notes 908

## Sources opened
- erdosproblemaday.com/problem/908, Formal Conjectures 908.lean, plasma-ai/erdos E0908 with its library cards on Laczkovich 1980 and de Bruijn 1951 (one claim: Laczkovich 1980). mm.py: no counted partials.
- Laczkovich 1980: read in the scan of volume 35 at real-j.mtak.hu/7443 (its robots file excludes only /cgi/; one download). Read: introduction, Theorems 2 to 5 with their proofs or statements, the remarks and Problems 1 to 3 at the end. His theorems on one-variable differences assume them for every h; the proof of Theorem 5 passes from almost every h to every h by the group property. Other restricted sets are not considered.
- Keleti, Fund. Math. 157 (1998): full text. The weak difference property is treated in Lemma 2.12, Theorem 2.13, Corollary 4.4 and Proposition 4.5, for all h only; restricted H only for measurable functions.
- Keleti, Real Anal. Exchange 23 (1997/98): author's copy, Theorem 3.2 with its proof read as an image.
- Host, Méla, Parreau 1991: numdam (robots file allows /item). Sections 2.3 to 2.5, 3.1, 5.3 and 5.4 read. Corollary 2 in 5.4 with the proposition in 3.1 and the theorem in 2.5 contains the circle-valued positive half.
- Helson, Cocycles on the circle, J. Operator Theory 16 (1986), 189-199: free scan at jot.theta.ro (robots file allows it). Read: introduction (definition of trivial cocycles), Theorem 6, section 4 from formula (4.8) with Theorem 13, p. 198 with the quotation of Moore and Schmidt.
- K. Schmidt, Ergodic Theory Dynam. Systems 1 (1981): Theorem 3.2 and the definitions before it, and the introduction.
- Edwards, J. Austral. Math. Soc. 8 (1968), pp. 250-251: the question for a restricted set of increments and locally integrable f; quotation of de Bruijn for L^1_loc.
- Jamneshan and Tao, arXiv 1911.12033: only the statement of the Moore-Schmidt theorem (their Theorem 1.1, quoted from Theorem 4.3 of Moore and Schmidt).
- Three Lean repositories on 908 (readme files): formal proofs of Laczkovich's theorem for all h.

## Not opened
- Moore and Schmidt, Proc. London Math. Soc. 40 (1980). Quoted from Helson, from Host, Méla and Parreau, and from Jamneshan and Tao, only for irrational rotations.
- Helson and Merrill, Cocycles on the circle II (1988): publisher's site not accessible to us. Quoted from Host, Méla and Parreau.
- Mátrai 2003 (Project Euclid blocks automated access) and Laczkovich's survey "The difference property" (2002). The survey is the most likely place for an earlier remark on restricted H.
- Janssen's note of 1981 simplifying Laczkovich's proof: by its abstract, only all h.

## Searches (28 December)
- DataCite: "measurable differences" with "weak difference property"; Laczkovich; N-sets with cocycles; "difference property" with restricted increments; Zenodo titles with 908. Nothing related.
- GitHub: ghprior.sh 908 (twice, second time with "N-set"), ghtree.py 908, eight short name queries (measurable differences, weak difference property, erdos 908, laczkovich, laczkovich theorem, N-sets, difference property, helson cocycles), one code search. Only Lean versions of Laczkovich's theorem.
- OpenCitations and Crossref: 15 papers citing Laczkovich 1980 and 39 citing Host, Méla and Parreau, by title. None on this question.
- Web search: six queries. Nothing.
- OpenAlex and zbMATH were not searched.

## Checks
- PROOF.md was re-read line by line once by its author (the same AI). No independent proof or formalisation.
- code/check1.py: finite model of steps 4 to 6 of section 4 (the measure is drawn at random and only its gap is computed; the uniqueness in step 7 is not tested); check2.py: blocks and inequalities of section 6; check3.py: Lemma 4. In the three blocks with random signs of check2.py the truncation at height 10 is never active; a fourth block, with all signs +1, tests (9) with active truncation, and its variance is below 1/4, which shows why the signs are needed. Nothing tests the measure-theoretic steps (Borel graph, closed graph, linear functional).

## Doubts
- How much of the real-valued statement specialists would call known after Host, Méla and Parreau: going from circle-valued to real cocycles (step 8) is a theorem of Moore and Schmidt (1980), quoted in Helson 1986, p. 198.
- No paper we opened asks the question for arbitrary f and a restricted set H. (Edwards asks it for locally integrable f.) The result completes Laczkovich's theorem; it does not answer a question printed by an author.

## Failed or dropped ideas
- Finitely additive measures on Γ instead of the σ-compact group Γ': it works for F_σ sets H only. The σ-compactness argument of Host, Méla and Parreau removed the hypothesis.
- The same counterexample for bounded differences: for very lacunary frequencies it does not work, so nothing is claimed there.

## Submissions of others
On 28 December nobody had submitted anything on 908 at erdosproblemaday.com, and the site has no working report on it (/report/908 answers 404).

## Review before publication
A second AI agent (no human) reviewed the folder on 28 December. It rederived every step and constant of PROOF.md and found no error and no gap. Its main objection was about credit. Each point was checked at the source and applied:
- Proposition A was called new. It follows in a few lines from Host, Méla and Parreau (1991) and Moore and Schmidt (1980). The short proof is now in section 1. Checked here: "trivial" in Host, Méla and Parreau (5.4) and in Helson (section 1 and formula (4.8)) allows constants and not the characters e(kx). So step 2 of the short proof gives exactly the hypothesis of Moore and Schmidt, and the divisibility argument of step 8 is not needed there. The remark after step 7 shows directly that k_h = 0 if the group is not an N-set.
- For countable H the existence of non-trivial cocycles follows from K. Schmidt (1981), Theorem 3.2.
- What remains new: the exact condition for arbitrary f and restricted H, the counterexample for uncountable N-sets, one f for all q.
- The body said "the theorem remains true if H is not null". This is false for the literal conclusion; it now speaks of conclusion 2.
- Relation to our text on Problem 907: Proposition B is one inclusion of Theorem 3 there, and for a fixed q that theorem gives a measurable counterexample.
- Added on a suggestion of the reviewer: Corollary D.
- Programs: headers corrected, a block with active truncation, a time limit.
- Corollary D and the remark after step 7 (k_h = 0) were written after that review. They were checked only by the instance of the same AI that coordinated the work.
