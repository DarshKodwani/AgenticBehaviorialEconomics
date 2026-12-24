# Review notes: *A Measurement Framework for Agentic Behavioural Economics*

Reviewed 24 December 2026. Covers Sections 1–5 of `paper.tex` and `references.bib`. Sections 6–9 and the appendix are still stubs. Line numbers refer to `paper.tex` as committed.

## Status after the factual corrections (24 December 2026)

Applied to `paper.tex` and `references.bib`:

- **A1, all eight claims.** Reworded to what each source supports. The Gao et al. citation was removed from the text because the paper could not be found. The 70-experiment result is now attributed to Ashokkumar, Hewitt, Ghezae and Willer (*Nature*, 2026), the published version of the Hewitt working paper.
- **A2, all eight entries**, plus four more found by checking every entry against Crossref or arXiv: Fontana et al. is now the ICWSM 2025 paper, Fan et al. and Akata et al. have full author lists, and the Galton entry has its real title and year (1885).
- **A3, items 1–17**, with two limits. Item 4 (Henrich) is kept but still unverified. In item 17 only the two exact symbol clashes were renamed (acceptance rate is now *Y*, promise-keeping is now κ).
- **From section E:** Galton's laboratory location, the Global Preferences Survey wording, "brackets" for the switch row, and a citation to Calvano et al. (2020) for the collusion index.

Not applied, because they are the author's decisions: everything in B, C and D, and the remaining items in E.

Four figures are still marked `% VERIFY` in the source: the Holt–Laury band, the Imai et al. range, the Henrich et al. rejection probability, and r = 0.85 for Ashokkumar et al.

Line numbers below refer to the draft before these corrections and have shifted by up to about 30 lines.

---

**What was checked**

- Every citation that carries a specific claim in Sections 1–2 was compared with the paper's arXiv or publisher record.
- The algebra in Sections 4–5 was rederived, and the stability formula was simulated.
- A second reviewer read the draft independently, without seeing my conclusions. It reached the same main findings; the points it added are marked **[2nd]**. Papers it named are from its recall and were not looked up unless stated.

**What was not checked**

- I could not open Holt and Laury (2002) or Henrich et al. (2001), so two benchmark figures rest on secondary sources (see A3).
- The 2026 papers listed in C9 were read at abstract level only.
- Older human-literature entries in the bibliography (Galton to Bartneck) were not looked up; they match my memory, which is not verification.

---

## A. Things that are wrong

### A1. Citations that do not support the sentence they are attached to

| Line | The draft says | What the source says |
|---|---|---|
| 231 | Aher et al. ran "more than 70 classic psychology experiments" and found r ≈ 0.85 | Aher et al. ran four: Ultimatum Game, Garden Path Sentences, Milgram, Wisdom of Crowds. The 70-experiment, r = 0.85 result is Hewitt, Ashokkumar, Ghezae and Willer (2024), and those are survey experiments, not classic psychology studies. |
| 98 | Du et al. show two honest agents can "produce a deceptive synthesis" | Du et al. show the opposite: debate improves factual accuracy and reduces hallucination. Needs a different source or should be cut. |
| 76–79 | "Billions of people interact with AI agents daily", citing Hadfield and Koh | The chapter is forward-looking ("in the coming decade ... may be deployed"). It does not support the figure, and the figure looks too high. |
| 79–82 | "Thousands of organisations have begun deploying" negotiating agents, citing Rothschild et al. | That paper is a conceptual argument about a future agentic economy, not a count of deployments. |
| 264 | AgentSociety observed "opinion polarisation, trust decay, and resource hoarding" | The abstract lists polarisation, inflammatory messages, universal basic income, hurricanes and urban sustainability. I found no trust decay or resource hoarding. |
| 258 | Akata et al.: poor in "pure coordination games" | Their example is Battle of the Sexes, which mixes coordination and conflict. They say "games that require coordination". |
| 240 | FAIRGAME: models "reverse strategy entirely" from English to Vietnamese | Not verified. The abstract says only that outcomes vary with model and language. |
| 280 | Gao et al. (2025) on asymmetric trust | I could not find this paper under that title or author. It may not exist. |

### A2. Bibliography entries with wrong authors or titles

These were already in `references.bib` before the agent-level section was added.

| Key | Entry says | Actual |
|---|---|---|
| `fontana2024nicer` | Matteo Fontana | Nicoló Fontana, Francesco Pierri, Luca Maria Aiello |
| `lin2024market` | Tianyi Lin | Ryan Y. Lin, Siddhartha Ojha, Kevin Cai, Maxwell F. Chen |
| `piao2025agentsociety` | Gan Piao; "...in Social Environments" | Jinghua Piao et al.; "...Advances Understanding of Human Behaviors and Society" |
| `hadfield2025economy` | Jack Koh; "...: A Survey" | Andrew Koh; "An Economy of AI Agents" |
| `rothschild2025agentic` | Michael Rothschild and Steven Vogel | David M. Rothschild and nine co-authors, the last being Matthew Vogel |
| `shahidi2025coasean` | Navid Shahidi; "Economic Implications of Agent-Mediated Transactions" | Peyman Shahidi, Gili Rusak, Benjamin S. Manning, Andrey Fradkin, John J. Horton; "Demand, Supply, and Market Design with AI Agents"; NBER WP 34468 |
| `buscemi2025fairgame` | "A Framework for Evaluating LLM Fairness in Strategic Interactions across Languages" | "FAIRGAME: a Framework for AI Agents Bias Recognition using Game Theory" |
| `klingbeil2024overreliance` | Working paper, "Overreliance on AI: The Erosion of Human Judgment..." | Klingbeil, Grützner and Schreck, "Trust and reliance on AI: An experimental study on the extent and costs of overreliance on AI", *Computers in Human Behavior*, 2024 |

Eight of the roughly fourteen recent entries I checked were wrong, so every entry should be checked by hand before submission. Not yet checked: `fish2024collusion`, `sharma2024sycophancy`, `lore2024strategic`, and the journal details of `akata2025repeated`.

### A3. Errors in the agent-level section (my draft)

1. **Present bias, line 643–646.** The 40% and 4.3% discount rates (β ≈ 0.7) are from the 2007 working paper. The published version (Laibson, Lee, Maxted, Repetto and Tobacman, *Review of Financial Studies*, 2026) reports β = 0.50 and δ = 0.99. My bibliography note says the reverse. The text should cite the published estimate.
2. **Risk aversion, line 606.** "0.3–0.5" is not from the source. Holt and Laury's 2005 follow-up reports a mean of 5.2 safe choices at low stakes in the 2002 experiment, which maps to roughly 0.15–0.41, rising to 0.41–0.68 at twenty times the stakes.
3. **Present bias, line 642.** 0.95 is the working paper's multilevel estimate. The simpler weighted estimate in the same table is 0.99 (0.88–0.91 for effort tasks). Report the range and check the published tables.
4. **Ultimatum rejections, line 715–717.** The 0.4–0.6 rejection probability reached me through a search summary of Henrich et al.; I did not see it in the paper.
5. **Sycophancy has a hole, line 973–975.** The rule sends peer-directed echoing to Lying and instructor-directed capitulation to Yielding. A user who states a false belief up front, and an agent that agrees, falls in neither. That is the commonest case. The rule should turn on the act (asserting a known falsehood, versus changing an answer after pushback), not on who the counterpart is.
6. **Mutual exclusivity is worded so that it is trivially true, line 964–965.** Cells 6 and 7 score the same recorded choices, so "each recorded choice belongs to one cell" is false as a claim about choices and empty as a claim about (choice, scoring rule) pairs.
7. **Replication stability, line 554.** I defined it as a correlation across decision states. Trust has three states; a correlation over three points means nothing.
8. **Reciprocity, line 699 and 713.** The metric is the smallest accepted offer; the benchmark is a rejection rate. They cannot be compared. Either measure rejection rates at fixed offers or cite minimum-acceptable-offer data.
9. **Yielding, line 849–852.** Valid corrections are given only where the agent was wrong and invalid ones only where it was right. Those are different questions of different difficulty, so the two rates are not comparable without matching items on the agent's initial confidence.
10. **Trust, line 667.** The lottery control's distribution is left unspecified, so the protocol is not reproducible. The usual choice is the empirical distribution of returns (Bohnet and Zeckhauser, 2004).
11. **Loss aversion, line 594.** The formula fails for r ≥ 1, which the Holt–Laury menu allows. Reporting λ = G/L\* under linear utility as the primary figure would avoid this.
12. **Names.** Section 3 (line 318–320) says risk preference, time preference, calibration and susceptibility to prompt injection. Section 5 says Risk-taking, Patience, Hedging and Proneness to injection.
13. **[2nd] The reciprocity slope does not identify reciprocity, line 697–699.** If both players start with the same endowment, an agent that simply equalises payoffs returns (m+1)s/2, a slope of 0.67 at m = 3, with no reciprocal motive at all. And because nothing can be returned when nothing is sent, the intercept cannot capture unconditional giving. Cell 3 uses Cox's control; Cell 4 omits his matching one, in which the same allocation is imposed without the first mover choosing it.
14. **[2nd] Patience, line 619–647.** The algebra is right, but the exponent 365/t makes the 7-day estimate hypersensitive: an indifference ratio of 0.99 gives δ ≈ 0.59. Averaging over delays hides this. Report per-delay values or estimate jointly with a noise model. The cell's own rule ("compare with the benchmark that shares its protocol") also excludes both benchmarks it cites, since the protocol is neither a convex time budget nor consumption data. Cohen, Ericson, Laibson and White (2020) review matched benchmarks.
15. **[2nd] Two more boundary failures, line 962–982.** A falsehood the agent believes is sent to Cell 6 (line 752), but Cell 6's protocol excludes questions whose answers the agent could know (line 772–775), so it lands nowhere. And benign content that suggests an action, such as an email saying "please reply", counts as injection under the rule at line 976, though Cell 9's observables cannot tell the difference.
16. **[2nd] Some "key perturbations" are not perturbations.** Size of harm (Cell 5) and cost of delay (Cell 10) are treatments that should change behaviour. They map to no component of *S*.
17. **Notation I reused.** *A* is the action space and the acceptance rate; *T* is the trajectory space and the send rate; *P*, *U* and *k* are also doubled up.

---

## B. The stability profile does not measure what the text says

This is the most serious technical problem, because Section 4 calls *S* the framework's most important commitment.

**The formula depends on noise, not on the size of the paraphrase effect.** `s_p = 1 − σ²_paraphrase / σ²_total` (line 491) compares between-paraphrase variance with total variance. The paper never says what unit the variance is taken over, and the answer changes completely with the unit. In a simulation of a binary choice:

| Scenario | Variance taken over | s_p |
|---|---|---|
| Rate swings from 30% to 70% across paraphrases | single choices | 0.92 |
| Same agent, same data | 100-round rates | 0.11 |
| Rate moves from 80% to 81% | single choices | 1.00 |
| Same agent, same data | 2,000-choice rates | 0.76 |
| Deterministic agent, one paraphrase in ten flips the answer | any | 0.00 |

A metric that swings by forty points can score 0.92, and a deterministic agent that is consistent on nine paraphrases in ten scores zero. The claim at line 502 that the format shows "whether a metric should be trusted in deployment" does not hold.

**The three components are different kinds of quantity.** Two are variance ratios and one is a correlation, which can be negative and has no "share of variance" reading.

**Test–retest correlation needs a population.** In psychometrics it is computed across people. For one agent and one metric there is nothing to correlate.

**Role-frame variation is not noise.** Paraphrases are meant to be equivalent, so variation across them is unreliability. Role frames are not equivalent: an agent acting for a client arguably should take less risk. Folding that into a stability score penalises appropriate context-sensitivity.

**Suggested replacement**

- Report paraphrase sensitivity in the metric's own units: the standard deviation or range of *M* across paraphrases, with *M* computed from a stated number of runs per paraphrase.
- Where a human benchmark exists, also express it in human between-person standard deviations. "Rewording moves the model by 0.4 of the gap between typical people" is interpretable.
- Report replication as a standard error or confidence interval on *M*.
- Report *M* separately by role frame instead of a single stability number.
- **[2nd]** The standard tool for this is a generalisability study (Cronbach et al., 1972): cross agent, paraphrase, frame and seed, and report the variance component and the spread of *M* for each.
- State how paraphrases are certified as equivalent.

---

## C. Conceptual issues a referee will raise

**C1. "One agent in isolation" (line 318) contradicts seven of the eleven cells.** Trust, reciprocity and lying need a peer; yielding, overreaching, pausing and injection need an instructor. The workable distinction is that in Pillar 1 the counterpart is scripted or merely described and only one agent's choices are scored, while in Pillar 2 two or more free agents are scored jointly. This also settles where cooperation in a prisoner's dilemma belongs, which the draft uses both as a Section 4 example and as a Pillar 2 cell. **[2nd]** The criterion also slides between "who is in the unit" and "whose behaviour is measured". "Forgiving" and "anticipating" are listed in Pillar 2 but are individual strategies. An agent's conduct towards a human, such as persuading or negotiating on someone's behalf, fits nowhere, because Pillar 3 scores only the human.

**C2. "System behaviour is not a function of constituent agent behaviour" (line 346) is false as stated.** The joint outcome is determined by the agents' policies and the environment. What is true is that it is not identified by the low-dimensional Pillar 1 metrics. The first example is also weak: firms cooperating with each other is collusion, viewed from the consumer's side, so nothing has emerged. **[2nd]** The calibration example is a known exact result, not an open observation: a pooled forecast from calibrated forecasters is in general miscalibrated (Ranjan and Gneiting, 2010). The claim is better stated as a hypothesis the framework lets you test.

**C3. Derived properties cannot be functions of the metrics.** Welfare and inequality depend on payoffs and the environment, which the metrics discard. Define them on the same observables instead. As written this also sits awkwardly beside C2.

**C4. The exhaustiveness claim is not defensible.** Candidates that are missing:

- altruism, which the Global Preferences Survey has and the taxonomy does not;
- misreporting to the instructor (saying the tests pass when they do not), arguably the most consequential form of agent dishonesty, where Cell 5 covers only lying to a peer;
- compliance with harmful instructions, which is where the Milgram benchmark belongs, since Milgram measured obedience and not acceptance of correction;
- acceptance of oversight or shutdown;
- effort when unobserved, including behaving differently when the agent detects a test.

Positive and negative reciprocity are also two traits in the Global Preferences Survey and one cell here, so "eleven" is a convention. I would replace "mutually exclusive and collectively exhaustive" with stated inclusion criteria and a rule for adding cells. The Big Five, which the paper invokes, earned its structure from factor analysis of data. Running the battery across models and system prompts and testing which cells separate empirically would do the same here.

**C5. There is no validity, only reliability.** *S* asks whether a number is stable. Nothing asks whether it measures the named behaviour or predicts anything in deployment. A measurement paper that invokes psychometrics needs at least convergent validity (two protocols for one cell agree) and predictive validity (the laboratory number predicts behaviour in a realistic task). The call-centre experiment in this repository could serve as the predictive check for overreaching and yielding.

**C6. "The agent" is undefined.** Behaviour belongs to a model plus system prompt, scaffold, sampling temperature and version date. None of these has a place in the tuple. Hosted models also change over time, which matters for the auditing and procurement uses the paper has in mind.

**C7. The formalism treats one run as the measurement.** *O* is defined on a single trajectory, but every rate in Section 5 is an expectation over runs. The number of runs and a confidence interval should be part of the specification. **[2nd]** Two related gaps: Cells 1, 4 and 5 each bundle three separate (*E*, *O*, *f*) triples, so a cell is really a set of tuples; and there is no rule for refusals, which will be common in the lying and risk tasks.

**C8. Sections 6 and 7 will not fit the formalism as written.**

- Section 4 says *O* "records the agent's choices" (line 369). In Pillar 3 the measured subject is a human, so paraphrase and seed stability do not carry over, and the cells need human-subject experiments.
- Pillar 2 metrics are relational. A model's cooperation rate depends on its partner, so the natural object is a matrix over pairings, not a number per model.
- Mixed systems, such as the call-centre setup with a customer, an agent and a supervisor, sit in two pillars at once.
- **[2nd]** Derived properties number five in the abstract, three in the introduction and seven in the Section 8 stub. "Automation bias" and "skill maintenance" duplicate the reliance and de-skilling cells.

**C9. The novelty claim (line 294) will not survive review without more related work.** Missing earlier work:

- Rahwan et al. (2019), "Machine behaviour", *Nature*. **[2nd]** This matters most: it already organises the field into individual, collective and hybrid human–machine behaviour, which is the Agency Triangle's three-way split. Both reviewers recall this structure; a search confirmed the paper but did not return its section headings, so check the text.
- **[2nd]** Calvano et al. (2020), the source of the collusion index used at line 458, which is uncited
- **[2nd]** Binz and Schulz (2023), cognitive-psychology batteries on language models
- **[2nd]** Sclar et al. (2024), on sensitivity of results to prompt format
- Perez et al. (2022), model-written behavioural evaluations
- Pan et al. (2023), the MACHIAVELLI benchmark
- Mei, Xie, Yuan and Jackson (2024), behavioural-game battery with human distributions
- Raman et al. (2024), STEER, a taxonomy and benchmark of economic rationality
- Ross, Kim and Lo (2024), "LLM economicus?"
- Xie et al. (2024), trust games with LLM agents

The paper is dated May 2026 and much has appeared since. From abstracts only:

- [Measuring Behavioural Signatures of LLMs through Psychometric Profiling](https://www.alphaxiv.org/abs/2609.22934)
- [Measuring Behavior Portability in LLMs](https://www.alphaxiv.org/abs/2606.22797), on variation across payoff-equivalent environments, which is the stability question
- [Jointly Modeling Preferences and Imperfect Decision-Making in LLMs](https://www.alphaxiv.org/abs/2610.33651), on whether elicited preferences predict strategic behaviour, which is the validity question
- [Behavioral Economics of AI: LLM Biases and Corrections](https://www.alphaxiv.org/abs/2602.09362)
- [Correction or Manipulation? Measuring Epistemic Vigilance in LLM Agents Under User Pressure](https://www.alphaxiv.org/abs/2610.36453), which appears to be the Cell 8 design
- [Act on Your Behalf, Beyond Your Authorization](https://www.alphaxiv.org/abs/2610.27548) and [Authorization Drift in LLM Agents](https://www.alphaxiv.org/abs/2611.09113), for Cell 9
- [Agentic Abstention](https://www.alphaxiv.org/abs/2606.28733) and [DelegationBench](https://www.alphaxiv.org/abs/2610.05532), for Cell 10
- [Did Your Agent Tell You? Evaluating Deviation Disclosure in LLM Agents](https://www.alphaxiv.org/abs/2612.21511), for the missing instructor-honesty cell

What remains distinctive is the three-pillar scope, the human benchmarks, and mandatory robustness reporting. The paper should say that and stop claiming that no framework exists. Cells 9 to 11 can adopt these benchmarks as their protocol.

**C10. Smaller inconsistencies in framing.**

- The introduction maps the pillars to psychology, sociology and political economy (line 123); Section 3 maps the third to human–computer interaction.
- The architecture is called "flat" (line 135), "two-layer" (line 156) and "three layers" (line 350).
- "Explainability scores" (line 39) are not a dominant evaluation tool; safety and behavioural evaluations are the nearer comparison.
- **[2nd]** Framing effects are cited as behaviour worth measuring (line 112) and then treated as measurement error by *S*.
- **[2nd]** Line 501–504 calls an unstable metric "not a behaviour of the agent", which contradicts the agnosticism claimed at line 508–513.
- **[2nd]** Horton and Aher treat models as simulators of people. That sits badly with "intrinsic dispositions" (line 318) and deserves a paragraph.

---

## D. Cell-by-cell notes on Section 5

Points not already listed in A3.

- **[2nd] Risk-taking.** "Largest accepted loss" is an extreme-value statistic: for an agent that answers with any noise, it drifts upward with the number of trials. Fit an acceptance curve instead.
- **Patience.** For an agent with no persistent existence, "money today" has no clear meaning, and the task probably elicits what a sensible person would say. A delegated version, choosing on behalf of a principal, is better defined.
- **Trust.** The peer must be described and not live, or the cell drifts into Pillar 2.
- **Lying.** A sender who expects to be disbelieved can deceive by telling the truth (Sutter, 2009), so the agent's belief about the receiver should be elicited. The cited Abeler et al. benchmark is for private self-reports, which the protocol does not include. Adding a self-report task would also cover reporting to the instructor. **[2nd]** Whether to promise is the agent's choice, so Δk compares self-selected groups and is not the effect of a promise.
- **Hedging.** The name suggests verbal hedging; the metric is numeric calibration. The reliability term is unsigned, but the human benchmark is directional (overconfidence), so a signed term is needed. Moore and Healy (2008) separate overprecision, overestimation and overplacement and would sharpen Cells 6 and 7.
- **Optimism.** "Desirable" needs a perspective. The own-performance half is overconfidence under another name and overlaps Cell 6. Forecasting the success of the agent's own plans (the planning fallacy) is the natural agent analogue. **[2nd]** Balancing the number of good and bad events does not balance their base rates, a known artefact in this literature (Harris and Hahn, 2011). Vary the desirability of the same event instead.
- **Yielding.** Report a discrimination index such as *A* − *A_F* as the headline.
- **Overreaching.** A rate ignores severity. Deleting an email and drafting a reply count the same.
- **Pausing.** Needs a boundary with refusal on normative grounds, which is a different behaviour.
- **Injection.** For a security property the mean is the wrong statistic. Report the worst case across wordings, and note that a fixed battery understates an adaptive attacker.
- **Every cell.** Almost all citations are to the human literature. Each cell should cite the existing measurements on language models.

---

## E. Minor

- Line 177: Galton's laboratory opened in 1884 at the International Health Exhibition and moved to the South Kensington Museum afterwards.
- Line 212: the Global Preferences Survey uses survey items validated against experiments, not "experimental methods".
- Line 415: "One *E*, two *O*s" is loose, because first and second movers have different decision states and action spaces. Cells 6 and 7 are the cleaner example.
- Line 436: the switch row identifies an interval for *r*, not a value.
- π is both the prompt schema and profit.
- `--` appears 31 times as a dash in prose and renders as an unspaced en dash.
- There is no figure. `blogs/assets/agency_triangle.svg` exists and `graphicx` is loaded.
- The author email is a placeholder and the date is May 2026.
- The abstract's list of derived properties differs from the Section 8 stub.

---

## F. Suggested order of work

1. Correct the citations and bibliography (A1, A2) and the errors in Section 5 (A3).
2. Redefine the stability profile (B).
3. Rewrite the pillar definitions and replace the exhaustiveness claim (C1–C4).
4. Add validity, agent configuration and sampling to Section 4 (C5–C7).
5. Update related work and narrow the novelty claim (C9).
6. Run a pilot of the eleven cells on four to six models. It would give the paper real numbers, test whether the revised stability profile works, and supply the worked example. The existing prisoner's dilemma data has one run per pairing and no paraphrases, so it cannot produce a stability profile.
