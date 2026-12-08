# LogicalFallaciesPE — The "Pro Enough" Guide to Logical Fallacies & Debate Strategies

A friendly, zero-gatekeeping, deeply practical guide to dissecting arguments, spotting logical and statistical traps, steelmanning opposing views, and debating constructively in classrooms, engineering reviews, civic forums, and everyday life.

## Files in This Repository

- **[`pro-enough-logical-fallacies-debate-guide.md`](pro-enough-logical-fallacies-debate-guide.md)** — Full Markdown source (34 sections across 6 parts, 4 appendices, 7 custom SVG figures, 7 Mermaid diagrams, and hands-on exercises).
- **[`pro-enough-logical-fallacies-debate-guide.html`](pro-enough-logical-fallacies-debate-guide.html)** — Standalone, offline, print-ready HTML handout (all SVG figures and diagrams inlined).
- **[`pro-enough-logical-fallacies-debate-guide.pdf`](pro-enough-logical-fallacies-debate-guide.pdf)** — Ready-to-share Letter-size PDF version.
- **[`figures/`](figures/)** — 7 custom vector SVG illustrations plus [`make_figures.py`](figures/make_figures.py) to regenerate them.
- **[`code/`](code/)** — Runnable pure-Python verification lab ([`logic_lab.py`](code/logic_lab.py)) checking propositional truth tables, syllogistic counterexamples, Base-Rate / Prosecutor's Fallacy Bayes math, Simpson's Paradox, and Maplewood debate criteria sensitivity.

## What's Inside

1. **Part 1: How Arguments Actually Work (§1–§6)** — Why argumentation is a core life and engineering skill (90-second history from ancient Athens and Aristotle to modern RFC reviews), claims, premises, conclusions and hidden assumptions (enthymemes), validity vs. soundness and deduction/induction/abduction, Stephen Toulmin's six-part model, Ethos/Pathos/Logos/Kairos without manipulation, and burden of proof, presumption & falsifiability.
2. **Part 2: Formal Fallacies & Statistical Traps (§7–§11)** — Affirming the Consequent & Denying the Antecedent (with truth-table proofs and Python checks), syllogistic errors (Undistributed Middle and illicit terms), Fallacies of Composition and Division, Base-Rate Neglect & the Prosecutor's Fallacy (worked 1,000-person Bayes math), and Simpson's Paradox, Survivorship Bias & misleading charts.
3. **Part 3: Informal Fallacies — The Field Guide (§12–§18)** — Relevance fallacies (Ad Hominem, Poisoning the Well, Genetic Fallacy, Strawman, Red Herring, Whataboutism, emotional appeals), presumption fallacies (Begging the Question, False Dilemma, Loaded Question, No True Scotsman, Moving the Goalposts), ambiguity & shell games (Equivocation, Amphiboly, Motte-and-Bailey, euphemistic framing), causal fallacies (Post Hoc, Correlation vs. Causation, Slippery Slope), evidence & authority traps, and the Fallacy Fallacy plus cognitive biases.
4. **Part 4: Debate Strategy & Persuasive Craft (§19–§24)** — Steelmanning and Rapoport's Rules, framing, definitions & decision criteria, evidence hierarchy and quantitative grounding, calm Socratic cross-examination, the 4-step refutation method & "flowing" a debate, and defusing bad-faith tactics (Gish Gallop, Motte-and-Bailey retreats, Sealioning, tone-policing).
5. **Part 5: Running Project — The Maplewood Transit vs. Highway Expansion Debate (§25–§30)** — Six end-to-end chapters walking a realistic \$120 million municipal decision (Bus Rapid Transit vs. widening Route 14): resolution & shared fact sheet, mapping both sides with Toulmin, steelmanning with Rapoport's Rules, spotting and defusing eight live cross-examination fallacies, delivering a crisp 4-step rebuttal & impact weighing on the Flow Sheet, and an honest post-mortem scorecard.
6. **Part 6: Real-World Arenas & Troubleshooting (§31–§34)** — Formal debate formats in five minutes (Lincoln-Douglas, British Parliamentary, Policy, Oxford), workplace & technical debates (RFCs, design docs, "disagree and commit", executive pitches), high-stakes everyday & online disagreements including AI-generated persuasion, and a **"The Argument Just Went Off the Rails, Now What?"** troubleshooting playbook.
7. **Appendices A–D** — Logical Fallacies & Debate Cheat Sheet, complete A–Z Glossary, Where to Learn More, and Worked Answers to the Try It Yourself Exercises.

## Build

Regenerate the SVG figures, verify the logic lab, and build the standalone HTML and PDF using the Pro Enough guides kit:

```bash
python3 code/logic_lab.py
python3 figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-logical-fallacies-debate-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-logical-fallacies-debate-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
