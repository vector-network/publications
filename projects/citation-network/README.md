# Mapping the links between research papers

[Explore the interactive graph](https://vectorai.au/research/citation-network/) · Version 1.0.0

We searched OpenAlex for “record linkage” or “entity resolution” in titles and abstracts. We took the 3,000 most cited results and connected papers when one cited the other. We counted each pair once, regardless of direction. The largest connected group contains 1,998 papers and 7,710 links.

This selection favours highly cited papers. A link records a citation. It tells us nothing about whether the authors agreed.

## Verify the displayed network

Download the [project ZIP](https://vectorai.au/research/citation-network/citation-network.zip) and extract it. From the folder containing both files, run `python check_graph.py` with Python 3.11 or later. No packages or internet access are required.

The script reads the encoded data in graph-citations.js. It checks the size and connectivity of the displayed network and the counts attached to each paper. The largest direct count is 259. The largest number of distinct other papers reachable within two steps is 747. Three papers have no recorded year.

These checks cover the displayed graph. They cannot reconstruct the original search or identify individual papers. The file contains positions, dates, counts and pairs of numeric indices.

## Source

OpenAlex, 16 November 2026 · CC0. Priem, Piwowar and Orr (2022). [OpenAlex description](https://arxiv.org/abs/2205.01833) · [CC0](https://creativecommons.org/publicdomain/zero/1.0/)

Suggested citation — Vector Research. *Mapping the links between research papers*. Interactive visualisation, version 1.0.0. https://vectorai.au/research/citation-network/
