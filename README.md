# How many vertices are needed to realize a given homology group?

**English** · [简体中文](README.zh-CN.md)

**[English manuscript (PDF)](paper-en.pdf)** · [中文 PDF](paper-zh.pdf) · [Conversation](ORIGIN.md)

Newman showed how to realize a given finite abelian group $G$ as a subgroup of $H_{d-1}$ in a rationally acyclic complex. [His Question 2](https://arxiv.org/pdf/1707.09271v2#page=22) asks whether $G$ can be the **entire homology group** with the same order of growth in the vertex count. This manuscript proposes an affirmative answer. For fixed $d\ge 2$, the optimal order is $\Theta_d((\log |G|)^{1/d})$.

> Curiosity alone can be a sufficient reason to explore.
>
> — [Why I Choose Not to Sign My Name](WHY-UNSIGNED.md#english)

## How the question arose

Many spaces can have the same homology group. Could that group serve as a public key, with one of the spaces as a private key? This idea led to an inverse problem. Given a finite abelian group, how hard is it to build a space whose homology group is exactly the one prescribed? How small can the space be?

The person who started the conversation proposed the cryptographic idea and asked ChatGPT to pursue it. ChatGPT connected the problem to Newman's work, developed the construction, drafted the proof, and later prepared the Chinese manuscript. The [original Chinese exchange](ORIGIN.zh-CN.md) and its [English translation](ORIGIN.md) trace the discussion up to the first report of the result. ChatGPT translated the Chinese manuscript and the conversation into English.

This manuscript is open for discussion. The proof has not undergone peer review, and priority has not been established. Independent checks and pointers to related work are welcome.

## Main result

The manuscript addresses [Question 2 on page 22 of Newman's preprint](https://arxiv.org/pdf/1707.09271v2#page=22). Fix $d\ge 2$. Given a decomposition of a nontrivial finite abelian group $G$ into cyclic summands, the construction produces a simplicial complex with a complete $(d-1)$-skeleton. The resulting $d$-dimensional complex $X$ satisfies

```math
H_d(X;\mathbb Z)=0,\qquad H_{d-1}(X;\mathbb Z)\cong G.
```

“Exact” means that the **entire homology group** $H_{d-1}$ is isomorphic to $G$. Write $v_d(G)$ for the minimum number of vertices among such complexes. The manuscript gives matching upper and lower bounds up to constant factors.

```math
v_d(G)=\Theta_d\!\left((\log_2 |G|)^{1/d}\right).
```

The constants depend only on the dimension. In dimension two, the minimum grows like the square root of the logarithm of the group order.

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
