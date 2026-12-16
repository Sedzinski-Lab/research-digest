<!-- This page is made automatically. To correct a story, edit its page in the folder "weeks". -->

# Sedzinski Lab Research Digest

## 16 December 2026

### AI field news

#### OpenAI's new model watches video and works for hours

GPT-6.3 Astra takes in video and sound directly. Earlier models needed a transcript or single frames. In a new persistent mode it can work on one request for hours.

**For our lab:** The announcement doesn't mention microscopy. Test it on a public movie that is already annotated, never on unpublished data.

[Read the announcement](https://openai.com/index/introducing-gpt-6-3-astra/ "Introducing GPT-6.3 Astra")

*Announcement by OpenAI, 11 December 2026*

#### OpenAI says its AI cracked more famous maths problems

On 4 December it said that its AI had disproved the smooth Poincaré conjecture in four dimensions. (The original, three-dimensional one was proved in 2003.) Proof-checking software accepted the central step. On 12 December it claimed the abc conjecture, too. Mathematicians are still checking.

**For our lab:** No direct use for us, but a good habit to copy: the key step was checked by a separate program, not just trusted.

[Read the Poincaré report](https://www.nature.com/articles/d41586-026-03994-0 "OpenAI's maths claims") · [Read the latest report](https://www.nature.com/articles/d41586-026-04079-8) · [Read an explainer](https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/)

*News reports by Nature, 5 and 14 December 2026, and Quanta Magazine, 11 December 2026*

#### A flight recorder for medical AI finds hidden problems

MedLog, from Harvard Medical School, is a free protocol that records every use of a medical AI tool. Tests in four health systems showed things that even the developers had not known. One tool sent too many alerts. Another was worse at predicting missed appointments during heatwaves and snowstorms.

**For our lab:** Worth copying for image analysis: log what each AI tool did, and check it again when the microscope or the samples change.

[Read the paper](https://www.nature.com/articles/s41586-026-11510-7 "A universal log for medical AI") · [Read a free summary](https://hms.harvard.edu/news/monitoring-medical-ai-real-world) · [Get the code](https://github.com/mims-harvard/medlog)

*Peer-reviewed paper by Noori and colleagues, Nature, 8 December 2026*

#### Scientists say AI saves them a day a week, minus the checking

Google and MIT FutureTech surveyed more than 1,600 scientists. AI users reported saving eight hours a week on average. Half said that checking the output takes back more than a quarter of that time.

**For our lab:** Plan time for checking. The numbers are self-reported, and Google sells AI.

[Read the study](https://blog.google/innovation-and-ai/technology/ai/ai-science-research-december-2026/ "How scientists really use AI, according to new data")

*Company study by Google, 15 December 2026*

#### Nature asks biologists to test AI tools before they trust them

An editorial says that AI is changing biomedical research, but that some biologists used new tools without checking that they fit the job. It asks the field to agree on shared tests, and to keep teaching students to reason for themselves.

**For our lab:** A short, free read that would suit a lab meeting.

[Read the editorial](https://www.nature.com/articles/d41586-026-03979-z "Is biology AI's biggest challenge?")

*Editorial in Nature, 15 December 2026*

### Trending at AI conferences

NeurIPS, one of the biggest AI conferences, was held this month. The big trend was AI agents, which carry out whole tasks on their own: 6.8% of the 9,110 papers, up from 2.9% last year.

[See one researcher's count](https://mohammadi.cv/neurips/2026/)

#### The most popular paper lets AI read very long texts

The model searches a long text with small programs and calls itself on the pieces. This worked for texts up to 100 times longer than it can normally hold. The authors warn that costs can explode.

**For our lab:** Could help to answer questions across hundreds of papers.

[Read the paper](https://arxiv.org/abs/2512.24601 "Recursive Language Models") · [Get the code](https://github.com/alexzhang13/rlm) · [See the popular list](https://www.alphaxiv.org/conferences/neurips/2026)

*Peer-reviewed NeurIPS paper by Zhang and colleagues, first posted on 31 December 2025. Top of alphaXiv's NeurIPS list, with about 33,000 views*

#### A prize-winning way to choose which AI results to check

When AI labels wildlife photos and sound recordings, this method picks the few that an expert should check. For recordings, an estimated 10 hours per species came close to checking all 217 hours.

**For our lab:** The same idea could pick which cell tracks to check first.

[Read the paper](https://arxiv.org/abs/2609.25657 "Targeted Review for AI-Assisted Biodiversity Surveys: Active Continuous-Score Occupancy Modeling") · [Get the code](https://github.com/timmh/acorn) · [See all the prizes](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)

*Best paper award at NeurIPS 2026, by Haucke and colleagues, 8 December 2026*

#### A cell tracker that learns quickly from corrections

One HOCT model ranked first overall in the Cell Tracking Challenge, across 2D and 3D movies. In a simulated test on bacteria movies, 400 corrections cut its errors by 59%.

**For our lab:** It needs your images and cell outlines, then one command, with no Python to write. Movies with thousands of cells per frame must be cut into tiles.

[Read the paper](https://arxiv.org/abs/2607.11754 "Higher-Order Cell Tracking Transformer") · [Get the code](https://github.com/royerlab/hoct)

*Peer-reviewed NeurIPS paper by Bragantini and colleagues, first posted on 13 July 2026*

#### For organoid images, a bigger AI model is not always better

Twelve image models were compared on 12 public organoid data sets. The winner changed from task to task, and size said little about success. A small add-on trained on organoid images helped.

**For our lab:** Try two or three models on your own images before you choose one.

[Read the abstract](https://neurips.cc/virtual/2026/poster/150605 "Adapting Vision Transformers to Organoid Imaging")

*Peer-reviewed NeurIPS paper by Takagi, 8 December 2026. Summary based on the abstract*

### AI tools for research

#### AlphaFold now predicts which kinase acts on which protein

For more than 95% of known phosphate sites, nobody knows which kinase put them there. AlphaFold Kinome offers over 150 million ranked predictions for humans and five model organisms.

**For our lab:** Useful for human organoid data, and free for academic research. *Xenopus* is not covered.

[Read the announcement](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/ "AlphaFold Kinome: Mapping the internal wiring of the cell") · [Open the database](https://alphafold.ebi.ac.uk/)

*Announcement by Google DeepMind, 10 December 2026*

#### A free model that reads whole papers to find related ones

SPECTER3 takes in up to 32,000 tokens, roughly a whole paper. Its predecessor stopped at 512. In its makers' own tests, 82% of the relevant papers were in its top 100 results, up from 67%.

**For our lab:** It could rank new papers for this digest.

[Read the announcement](https://allenai.org/blog/specter3 "SPECTER3: Embeddings for scientific search and patent retrieval") · [Get the code](https://github.com/allenai/specter3)

*Announcement by Ai2, 8 December 2026*

#### DeepCell now segments and tracks cells on a laptop

Its four models find cells, nuclei and bright spots, and follow nuclei over time. Rebuilt in PyTorch, they are at least as accurate as before. An Apple laptop's graphics chip runs them up to 11 times faster than its processor.

**For our lab:** A quick second opinion next to Cellpose. The authors did not test it on Windows.

[Read the paper](https://www.biorxiv.org/content/10.64898/2026.12.03.771102v1 "Accessible deep learning models for cellular image analysis") · [Get the code](https://github.com/vanvalenlab)

*Preprint by Holtzen and colleagues, bioRxiv, 7 December 2026*

### Organoids

#### One model that outlines cells in 2D and 3D

Segment Anything for Microscopy 2 learned from more than 23 million labelled cells and nuclei. In automatic 3D segmentation it beat every tool it was compared with.

**For our lab:** The authors already used it on organoids. It runs as a napari plugin, so try it before you train your own network.

[Read the paper](https://www.biorxiv.org/content/10.64898/2026.11.12.766082v1 "Segment Anything for Microscopy 2") · [Get the plugin](https://github.com/computational-cell-analytics/micro-sam)

*Preprint by Archit and colleagues, bioRxiv, 17 November 2026*

#### Ten markers from four colour channels

Stain three proteins in one colour, and SemaPlex separates them again by their patterns. In flat cultures of human cells, eight of nine mixed markers closely matched images of each stain alone.

**For our lab:** More markers without a new microscope. The paper shows no 3D samples, and a faint junction stain (ZO-1) came out worst.

[Read the paper](https://www.nature.com/articles/s41592-026-03343-z "Generative semantic multiplexing (SemaPlex) for accessible and scalable multiplexed fluorescence imaging") · [Get the code](https://github.com/CancerSystemsMicroscopyLab/SemaPlex)

*Peer-reviewed paper by Gunawan and colleagues, Nature Methods, 15 December 2026*

### *Xenopus* and live imaging

None of these studies used frogs, but the methods could help with your movies.

#### Correct one cell track, and the next ones improve

This napari plugin shows one track at a time and uses each correction for the tracks that follow. In simulations that started from another tracker's result, it needed fewer corrections than repairing TrackMate's tracks afterwards.

**For our lab:** Could shorten the checking of cell tracks in frog skin. Tested so far on immune cells in narrow channels.

[Read the paper](https://www.biorxiv.org/content/10.64898/2026.10.06.756962v2 "A human-in-the-loop approach for faster cell tracking") · [Get the plugin](https://doi.org/10.5281/zenodo.22958019)

*Preprint by Mihaylova and colleagues, bioRxiv, version 2, 9 December 2026*

#### A tracker that learns cell divisions without hand labels

When a newborn cell lies closer to a neighbour than to its mother, trackers that go by distance pick the wrong parent. They missed at least 96% of these cases. This one missed 14 to 24%.

**For our lab:** Promising for crowded embryos. Tested only in *C. elegans*, with the nuclei already detected.

[Read the paper](https://www.biorxiv.org/content/10.64898/2026.11.17.767274v1 "Efficient 3D Cell Tracking by Integer Programming Guided by Self-Supervised Division Scores") · [Get the code](https://github.com/AnAncientMoon/Divtrack)

*Preprint by Hu and colleagues, bioRxiv, 25 November 2026*

---

**Earlier weeks:** [9 December 2026](weeks/2026-12-09.md)

Written with AI and not yet checked by the lab. Found a mistake? [Correct it](weeks/2026-12-16.md) or [tell us](../../issues/new). [How this works](HOW-IT-WORKS.md)
