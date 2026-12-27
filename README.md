# GraphReveal

[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/graphreveal)](https://pypi.org/project/graphreveal/)
[![PyPI - Version](https://img.shields.io/pypi/v/graphreveal)](https://pypi.org/project/graphreveal/)
[![Test](https://github.com/mdbrnowski/GraphReveal/actions/workflows/test.yml/badge.svg)](https://github.com/mdbrnowski/GraphReveal/actions/workflows/test.yml)

Have you ever needed an example of a graph that, e.g., is Hamiltonian, has exactly 8 vertices, and can be drawn on a plane without intersecting edges? Or wondered how many graphs of size 10 are bipartite, have no isolated vertices, and have exactly two components?

This package aims to answer some of your questions. You can search through all graphs with some reasonable order (currently 9 is the maximum) using a very simple DSL (*domain-specific language*).

<p align="center">
  <a href="https://asciinema.org/a/1277229"><img src="https://raw.githubusercontent.com/mdbrnowski/GraphReveal/main/assets/demo.gif" alt="GraphReveal demo" width="680"></a>
</p>

## Installation

Make sure that you have Python in a sufficiently recent version. To install the package using `pip`, you can use the following command:

```shell
pip install graphreveal
```

## Basic usage

Firstly, you should create the database:

```shell
graphreveal create-database
```

This process should take less than a second and will create a database of graphs with order no greater than 7. To use a larger database, add the `--n 8` or `--n 9` flag to this command (it should take no more than a couple of minutes).

### Some examples

```shell
graphreveal search "10 edges, bipartite, no isolated vertices, 2 components"
```

```shell
graphreveal count "5..6 vertices, connected"
```

```shell
graphreveal count "5 vertices, connected, not (eulerian | planar)"
```

Command `search` will print a list of graphs in [graph6](https://users.cecs.anu.edu.au/~bdm/data/formats.html) format.
You can use [houseofgraphs.org](https://houseofgraphs.org/draw_graph) to visualize them.
Command `count` will simply output the number of specified graphs.

### List of available properties

**Counts**: number first, e.g., `5 vertices`, `>= 2 edges`, `3..4 blocks`.

* `vertices` (alternatives: `verts`, `V`, `nodes`)
* `edges` (alternative: `E`)
* `blocks` (alternative: `biconnected components`)
* `components` (alternative: `C`)

**Parameters**: name first, e.g., `genus = 1`, `genus != 1`, `genus > 1`, `genus = 0..1`.

* `clique number`
* `genus`
* `independence number`
* `max degree` (alternative: `maximum degree`)
* `min degree` (alternative: `minimum degree`)

**Yes/no properties**: name only, e.g., `connected`.

* `acyclic` (alternative: `forest`)
* `bipartite`
* `complete`
* `connected`
* `cubic` (alternative: `trivalent`)
* `eulerian` (alternative: `euler`)
* `hamiltonian` (alternative: `hamilton`)
* `no isolated vertices` (alternatives: `no isolated v`, `niv`)
* `planar`
* `regular`
* `tree`

You can also negate any property using `!` or `not`.
Use `|` for alternatives (disjunction) and parentheses `()` for grouping.
Conjunction (`,` or `;`) binds tighter than `|`.
