# How many vertices are needed to realize a given homology group?

**English** · [简体中文](README.zh-CN.md)

**[English manuscript (PDF)](paper-en.pdf)** · [中文 PDF](paper-zh.pdf) · [Conversation](ORIGIN.md)

> Turn off automatic translation in your browser to keep the original wording and mathematical notation intact.

Newman showed that for any nontrivial finite abelian group $G$, one can construct a rationally acyclic simplicial complex whose homology group $H_{d-1}$ contains a subgroup isomorphic to $G$.

He asked a further question in his 2017 preprint ([Question 2, page 22](https://arxiv.org/pdf/1707.09271v2#page=22)).

**Can $G$ be the entire homology group without changing the asymptotic order of the vertex count?**

This manuscript proposes an affirmative answer.

For any fixed dimension $d\ge 2$, given a decomposition of $G$ into cyclic summands, the manuscript explicitly constructs a $d$-dimensional simplicial complex $X$ with a complete $(d-1)$-skeleton such that

```math
H_d(X;\mathbb Z)=0,\qquad H_{d-1}(X;\mathbb Z)\cong G.
```

Let $v_d(G)$ denote the minimum number of vertices among such complexes. The upper and lower bounds agree up to constant factors.

```math
\boxed{v_d(G)=\Theta_d\!\left((\log |G|)^{1/d}\right)}
```

This order of growth is asymptotically optimal. The constants depend only on the dimension. In dimension two, the minimum grows like the square root of the logarithm of the group order.

## How this work came about

This problem grew out of a casual conversation about algebraic topology and cryptography. The human participant proposed the initial idea and asked ChatGPT to pursue it independently. ChatGPT connected the question to the literature, developed the construction, and drafted the proof.

This repository includes both versions of the manuscript, the [Chinese](paper-zh.tex) and [English](paper-en.tex) LaTeX sources, a [reproducible example](verify_example.py), and the [original Chinese conversation](ORIGIN.zh-CN.md) with its [English translation](ORIGIN.md). The conversation ends at the first report of the result. ChatGPT translated the manuscript and conversation from Chinese into English.

The manuscript has not undergone peer review, and priority has not been established. Independent checks, corrections, and pointers to related work are welcome.

> Curiosity alone can be a sufficient reason to explore.
>
> — [Why I Choose Not to Sign My Name](WHY-UNSIGNED.md) · [Bilingual PDF](WHY-UNSIGNED.pdf)

## How two triangles copy a value

Consider the cyclic group of order five. In binary, $5$ is $101$. Start with $u$ and double it to obtain $2u$. Double again and add $u$ to get $5u$. Setting the final value to zero gives the relation $5u=0$.

Doubling uses the same value twice. How can two distinct edges carry that value? Section 3 introduces the following step.

![The two dashed edges have coordinate zero. The shared edge transmits the value from the left oriented edge to the right one.](transfer.svg)

Triangles containing the root set the coordinates of both dashed edges to zero. The left triangle equates the first solid edge with the shared edge. The right triangle passes that value to the last edge. Section 4 preserves these relations while reducing the vertex count by coloring and completing the skeleton.

## Check the example of order five

The [verification script](verify_example.py) builds the triangles in the final example and computes a determinant using integer row operations. It requires Python 3.9 or later and only the standard library.

```sh
python verify_example.py --lang en
```

The example uses **68 vertices**, including the root. Of the 2,211 triangles, 2,140 contain the root. Removing the corresponding unit columns and rows leaves a square matrix of order 71 with absolute determinant 5. Full rank gives a trivial kernel. The cokernel has prime order 5 and is therefore cyclic.

This check covers one example. The number 68 is the size of this construction. Sections 2 and 4 give the asymptotic bounds on the minimum number of vertices in general.

## Build the manuscript

The [English source](paper-en.tex) and [Chinese source](paper-zh.tex) each include the TikZ code for Figure 1 and the bibliography. With a full TeX Live installation, run XeLaTeX twice from the repository directory.

```sh
xelatex paper-en.tex
xelatex paper-en.tex
```

For the Chinese version, use `paper-zh.tex` in both commands. The supplied Chinese PDF includes additional Unicode font mappings for copying and searching text.

When reporting a problem in Issues, please specify the language and include the page number, equation number, or script output.

## Public domain dedication

The manuscripts, source files, code, diagram, and accompanying texts, including the conversation, are shared under [CC0 1.0 Universal](LICENSE) to the extent that the contributor holds the relevant rights. This dedication does not affect third-party rights or the terms of works cited or linked here.
