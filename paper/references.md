# References — Where AI Still Keeps Humans In The Loop

Carried from the mentorship's reference list (2026-07-03; found via Consensus academic search) and lightly adapted for this run. 20 peer-reviewed/preprint sources plus one conceptual anchor (Imas). Numbering is stable and used by `outline.md`; citation keys match `admin/literature-matrix.csv`. Citation counts were as of the July 2026 search — never put them in the manuscript.

**Verification status: NONE of these has been verified yet under the kit's rule** (open the source, confirm it says what you'll cite it for, log it in `admin/source-verification-log.csv`). That is Session 2's core work.

## A. Primary data and measurement (Data section)

1. **handa2025** — Handa, K., et al. (2025). [Which Economic Tasks are Performed with AI? Evidence from Millions of Claude Conversations](https://consensus.app/papers/details/ad9a4ffb3f655c8d81662b7ab2a8c3f5/). ArXiv.
   The core dataset paper: 4M+ Claude.ai conversations mapped to O*NET tasks; the ~57/43 augmentation/automation split the engine reproduces. Cite for data, taxonomy (directive, feedback loop, task iteration, learning, validation), and limitations.

2. **tamkin2024** — Tamkin, A., et al. (2024). [Clio: Privacy-Preserving Insights into Real-World AI Use](https://consensus.app/papers/details/8835d4a51b6557d3a84cf41b62f5538e/). ArXiv.
   The privacy-preserving analysis system behind the Economic Index. Cite in Data for how conversation data is analyzed without reading raw conversations, and the privacy-thresholds caveat.

3. **appel2025** — Appel, R., et al. (2025). [Anthropic Economic Index report: Uneven geographic and enterprise AI adoption](https://consensus.app/papers/details/1bef3953903450e69ef767f99d75b970/). ArXiv.
   Later AEI release (directive delegation rising 27%→39%). Cite in the data-currency paragraph: this paper analyzes the original 2025 release, and this source shows patterns shift across releases.

## B. Prior work using the same dataset (Introduction / related work)

Shows the paper joins an existing conversation rather than being the first secondary analysis.

4. **alain2025** — Alain, G., et al. (2025). [Evaluating User Interactions and Adoption Patterns of Generative AI in Health Care Occupations Using Claude: Cross-Sectional Study](https://consensus.app/papers/details/8cfdab02d8e458dba62a145e1f327592/). Journal of Medical Internet Research.
   Peer-reviewed secondary analysis of the same AEI dataset in a relational domain (healthcare); highest usage in patient-education roles. Direct precedent for the method and for the "user identity unknown" caveat.

5. **agarwal2025** — Agarwal, P., et al. (2025). [What Work is AI Actually Doing? Uncovering the Drivers of Generative AI Adoption](https://consensus.app/papers/details/7c97127230b15a50aaa56d459887159f/). ArXiv.
   Scores AEI-mapped tasks on seven dimensions (incl. social intelligence, creativity); 5% of tasks account for 59% of usage. The closest related work — differentiate: this paper is theory-driven (Imas), theirs dimension-driven.

## C. Task-based theory of automation and augmentation (Background)

6. **acemoglu2019** — Acemoglu, D., & Restrepo, P. (2019). [Automation and New Tasks: How Technology Displaces and Reinstates Labor](https://consensus.app/papers/details/67fdd8323f9f526eab894d8a2ea17a9b/). Journal of Economic Perspectives 33(2).
   Canonical displacement-vs-reinstatement framework. *Verify final venue: cite the JEP version, not the NBER WP.*

7. **acemoglu2018** — Acemoglu, D., & Restrepo, P. (2018). [The Race between Man and Machine](https://consensus.app/papers/details/47707f7cea7152b28b5b858e2f2ccd60/). American Economic Review.
   The formal task model with new-task creation. Cite once; the paper is descriptive, not general-equilibrium — do not over-lean.

8. **autor2015** — Autor, D. H. (2015). [Why Are There Still So Many Jobs?](https://consensus.app/papers/details/9bb8c684dbe3516cabc07b288e4dbf27/) Journal of Economic Perspectives.
   The complementarity argument and the gap between "can machines do it" and labor demand. Supports the opening move: capability vs observed use.

## D. AI exposure measurement — the capability-forecast contrast (Introduction)

9. **eloundou2023** — Eloundou, T., et al. (2023). [GPTs are GPTs](https://consensus.app/papers/details/36a60044641a583380a17ba909aa5ba8/). ArXiv.
   ~80% of US workers have ≥10% of tasks exposed. The benchmark capability-exposure study. *Verify: a peer-reviewed version appeared in Science (2024) — cite that.*

10. **felten2023** — Felten, E., Raj, M., & Seamans, R. (2023). [How will Language Modelers like ChatGPT Affect Occupations and Industries?](https://consensus.app/papers/details/a6fa565a92db5a93be359dc29b715a92/) SSRN.
    AIOE exposure scores; teachers among top-exposed. Useful contrast: education is high-exposure by capability yet augmentation-leaning in observed usage — exactly the paper's wedge.

11. **frank2019** — Frank, M. R., et al. (2019). [Toward understanding the impact of artificial intelligence on labor](https://consensus.app/papers/details/d8f24c80553e58bea3106b84daefefa5/). PNAS.
    The measurement-barriers paper. Cite in Data/caveats to motivate why observed-usage data is valuable and what it still cannot show.

## E. Observed complementarity evidence (Discussion)

12. **noy2023** — Noy, S., & Zhang, W. (2023). [Experimental evidence on the productivity effects of generative artificial intelligence](https://consensus.app/papers/details/2a2b31c4730c5bb784416a81dabd4d84/). Science.
    ChatGPT raised writing productivity ~40%, compressed inequality. For the creative-revision neighborhood.

13. **brynjolfsson2023** — Brynjolfsson, E., Li, D., & Raymond, L. (2023). [Generative AI at Work](https://consensus.app/papers/details/828f9c8033095d109f72e71f2c6f9955/). SSRN/NBER.
    Call-center AI: +15% productivity, largest for novices, facilitates learning. Human-facing service complementarity. *Verify final venue: published in Quarterly Journal of Economics (2025).*

14. **cui2026** — Cui, K., et al. (2026). [The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers](https://consensus.app/papers/details/ace1b73bbf0157bc8c3e59da5c6e1c94/). Management Science.
    +26% completed tasks for developers with AI assistants. For the software/debugging contrast — delegation-leaning use.

## F. Relational value and demand-side scarcity — the Imas bridge (Background / Discussion)

15. **imas2025** — Imas, A. (2025). *What will be scarce?* (essay). Local archive: `/Users/familyplate/ai-and-scarcity/sources/markdown/alex-imas-what-will-be-scarce.md`.
    The conceptual anchor: automation relocates scarcity toward goods/services where the human element, provenance, attention, or relationship is part of the value. **Not peer-reviewed; cite as an essay/working argument — and locate the public URL before submission.**

16. **deming2017** — Deming, D. J. (2017). [The Growing Importance of Social Skills in the Labor Market](https://consensus.app/papers/details/988765cbde8355d5bac1921f621ebf17/). Quarterly Journal of Economics.
    Social-skill-intensive jobs grew ~12pp of the US labor force 1980–2012. Backbone for relational comparative advantage.

17. **comin2021** — Comin, D., Lashkari, D., & Mestieri, M. (2021). [Structural Change With Long-Run Income and Price Effects](https://consensus.app/papers/details/a11910b6f69a5ab4a2c0407040b965fe/). Econometrica.
    The nonhomothetic-preferences workhorse. Formal foundation for Imas's demand-side mechanism. *(Consensus lists the 2015 WP year; cite Econometrica 2021.)*

18. **castelo2019** — Castelo, N., Bos, M. W., & Lehmann, D. R. (2019). [Task-Dependent Algorithm Aversion](https://consensus.app/papers/details/2914f59ddaca55cabbc281b16180e5c4/). Journal of Marketing Research.
    Lower algorithm trust for subjective/relational tasks. Behavioral micro-foundation.

19. **morewedge2022** — Morewedge, C. K. (2022). [Preference for human, not algorithm aversion](https://consensus.app/papers/details/84fe9e9f87555a9b81c7097304155f3a/). Trends in Cognitive Sciences.
    Reframes aversion as preference for humans in identity-relevant domains. Pairs with 18.

## G. Methods and neighborhood-specific evidence

20. **reimers2019** — Reimers, N., & Gurevych, I. (2019). [Sentence-BERT](https://consensus.app/papers/details/f7a80d897e4a55c48497e98a2c640cfa/). ArXiv/EMNLP.
    Standard citation for sentence-embedding semantic search. Cite in Methods; name the actual model used (all-MiniLM-L6-v2).

21. **wu2023** — Wu, R., & Yu, Z. (2023). [Do AI chatbots improve students learning outcomes? Evidence from a meta-analysis](https://consensus.app/papers/details/0b5a36de47035900b0d2edabd7ea5a14/). British Journal of Educational Technology.
    Meta-analysis of 24 RCTs: chatbots improve learning outcomes. Supports the learning/tutoring reading as complementarity.

## Mapping to article structure

- Introduction: 8, 9, 10, 15 (capability vs observed use; the scarcity question)
- Related work: 4, 5 (same dataset), 11 (measurement gap)
- Background/theory: 6, 7, 15, 16, 17, 18, 19
- Data: 1, 2, 3, 11
- Methods: 20 (embeddings), 1 (taxonomy/O*NET mapping)
- Discussion: 12, 13, 14, 21, plus 16–19 for the relational reading
- Caveats: 1, 2, 4, 11 (platform-specific, privacy thresholds, user identity, static O*NET)

## Verification to-dos (Session 2 start; complete by Gate 4)

- Every source: open it, confirm it says what it's cited for, log the row (T4). No exceptions, including sources I "know."
- Confirm final venues for the working papers: 6 (JEP 2019), 9 (Science 2024), 13 (QJE 2025); check whether 1, 2, 3, 5 remain arXiv-only.
- Locate the public URL for the Imas essay (15) — never cite the local archive path.
- First Monday reference format: check author guidelines at Session 1 and format accordingly.
