# graph-coloring-analysis
Course Project for COMP6651 (Algorithms) at Concordia

# Graph Coloring Algorithms: Analysis

Benchmarks **online graph coloring** on randomly generated **k-colorable graphs** using **First Fit** (general *k*) and **CBIP** (bipartite, *k = 2*). Performance is measured via **competitive ratio** (colors used ÷ optimal *k*) across multiple trials and graph sizes.

## What’s Included
- `graph.py` — Graph + Vertex data structures (adjacency-list representation/printing)
- `graph_generator.py` — k-colorable online graph generator; exports graphs as ASCII `.edges` files (default: `data/B_edges/`)
- `first_fit.py` — First Fit greedy online coloring (random vertex reveal order)
- `optimized_CBIP.py` — CBIP implementation for bipartite graphs (*k = 2*) with BFS-based partitioning
- `simulate.py` — experiment runner: generates graphs, runs algorithms, and prints a results table (**note:** it clears/recreates the `data/` directory)
- `graph_demo.py` — quick demo script to generate and print a single graph
- `data.zip` — pre-generated ASCII edge lists used for the report/tests



## How To
The .zip archive contains ASCII encodings of all of the graphs used in the tests whose results are shown in the project report.
- NOTE: simulate.py will delete any pre-existing 'data' directory to replace it with its own. Do not run 'simulate.py' if you intend to use the unzipped 'data' directory.

In order to test a series of k-colorable graphs...
- First, set the necessary parameters.
  - Open simulate.py in a text editor.
  - Lines 65-69 all have variables that influence how many graphs are generated.
  - Comments in the files explain what each parameter does.
- Once parameters are set, save the file and run simulate.py.
- When the tests are finished, a table with the testing results will be printed to the console.

In order to randomly generate a single graph...
- Open graph_demo.py and adjust the method parameters on line 6.
- Run graph_demo.py.
- The graph will be printed in the form of an adjacency list in the following format:
  (vertex name): (outgoing vertex name), (outgoing vertex name),...
  (vertex name): (outgoing vertex name), (outgoing vertex name),...
  ...

  
## Team Contributions
- **CBIP:** Sami Khalayli (with optimization contributions from Philippe Lizotte)
- **First Fit:** Philippe Lizotte
- **Tests:** Jiaxi Liu
- **Generator:** Jiaxi Liu
- **Report:** Philippe Lizotte, Sami Khalayli, Jiaxi Liu
