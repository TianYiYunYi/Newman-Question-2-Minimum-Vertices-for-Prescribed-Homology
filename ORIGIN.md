# From a Homology Group as a Public Key to Newman’s Question 2

**English translation** · [中文原文](ORIGIN.zh-CN.md) · [Project overview](README.md)

> **Editorial note**　ChatGPT translated this exchange from the original Chinese into English. The two prompts and two ChatGPT replies appear in chronological order, ending with the first report of a constructive proof answering Newman’s Question 2. One follow-up prompt after the first prompt has been omitted. Both replies are reproduced in full, including what they said at the time about the number of checks performed, peer review, and originality.
>
> Heading levels and mathematical notation have been formatted for GitHub. Platform citations in the original transcript appear here as 〔Ref. 1〕 and so on, with numbering starting over in each reply. The available transcript did not include the URLs behind these markers. Links given directly in the text are preserved. For local attachments, only the filenames and descriptions are included.

## 1. The original idea

### User

I came across an encryption method that uses large integers, and it gave me an idea. It seems to me that this kind of encryption has to do with an asymmetry of information and the fact that the same result can come about in many different ways. That got me thinking. Could I use a class of specially constructed topological spaces for encryption? The public key would be a homology group. I’d use a special construction to make lots of topological spaces give rise to the same homology group, and the private key would be one space chosen from among them. But I don’t know how encryption actually works, so I’m not sure if this idea is feasible. Could you look into it and give me your assessment?

### ChatGPT

I see. You want to investigate **whether the information lost in passing from a space to its algebraic invariants in algebraic topology could provide the mathematical basis for an entirely new public-key cryptosystem.** And you want its security to come from topology itself.

I’ve looked at some of the literature on cryptography, computational topology, and random topology. **I think this is worth investigating, and there are potentially viable approaches that haven’t been ruled out. But there’s one critical issue you’ll need to address in your original proposal.**

#### I. Has anyone explored this idea before?

I found several studies directly related to your idea.

| Study | Main idea |
|---|---|
| *A cryptographic application of the Thurston norm* (2020) | Uses fibered cohomology classes of 3-manifolds to devise a key agreement protocol. 〔Ref. 1〕 |
| *Homological Cryptography* (2025) | Encodes a secret in a homology class and hides it by adding boundaries. Currently a publicly archived research proposal. [Paper](https://scispace.com/papers/homological-cryptography-2ggdelndus19) |
| *The HyperFrog Cryptosystem* (2026) | Generates private keys using three-dimensional voxel spaces with special topological structure, but still relies on established hard problems in lattice-based cryptography. 〔Ref. 2〕 |
| *Rigid 3-Manifold Cryptography A* (April 2026) | Explicitly proposes using a 3-manifold as the private key and some of its topological invariants as the public key. 〔Ref. 3〕 |

The last paper is particularly interesting. Its starting point is very close to yours, though it draws on the geometric rigidity of 3-manifolds and invariants such as hyperbolic volume. It’s still a preprint, and the computational hardness it relies on hasn’t been adequately justified.

**Within the scope of this search, I didn’t find an established public-key encryption algorithm that uses an abstract homology group as its public key, a special topological space as its private key, and bases its security solely on the homology realization problem.**

So others have proposed the general idea, but there’s still room to explore the particular mathematical direction you’ve chosen.

#### II. Which part of your intuition might really matter for cryptography?

What you first noticed was a many-to-one map

```math
\mathcal F:\mathcal X\longrightarrow\mathcal A,
\qquad X\longmapsto H_*(X).
```

The homology functor discards so much information that, given $H_*(X)$, we generally have no way of identifying the original $X$.

There’s a subtle point here.

**There’s a big gap between mathematical noninvertibility and cryptographic one-wayness.**

Suppose you construct a billion spaces with the same homology group and then randomly choose one of them as your private key.

The sender knows only the public key, so the encryption procedure has no way of knowing which space you chose.

That means that if all billion spaces are valid private keys, then in principle every one of them must be able to decrypt the same ciphertext.

An attacker would only have to find any one of them.

So what you should really be aiming for is to satisfy all three of the following conditions at once.

- For a given homology group, there are many spaces with that homology group.
- Among them, only spaces satisfying some special condition can decrypt.
- It’s easy to construct such a special space and compute its homology group, but going in the other direction, it’s very hard to find even one space with this special property.

The **special construction** you mentioned at the outset is precisely the part of the whole idea that I think is most worth investigating.

#### III. We can prove outright that some approaches won’t work

Here’s a limitation I derived from your proposal.

Suppose you use a homology group with coefficients in a fixed field, for example

```math
H_k(X;\mathbb F_2).
```

Then, as an abstract group or a vector space, all the information it contains is determined by the Betti number.

If the space consists of $n$ cells, then

```math
0\leqslant\beta_k\leqslant n.
```

There are at most $n+1$ possible public keys.

Now an attacker doesn’t even need to study your topological construction. They can just keep running the publicly available key generation algorithm until they generate the same public key as yours, obtaining a valid private key in the process.

More precisely, if the different public keys occur with probabilities $p_i$, then the probability that two independent runs of the key-generation algorithm produce the same public key satisfies

```math
\boxed{\sum_i p_i^2\geqslant\frac{1}{n+1}.}
```

As long as the size of the space is polynomial in the security parameter, this probability is non-negligible. That alone violates a basic security requirement for public-key encryption.

Even if you publish the homology groups with field coefficients in every degree, the same argument holds as long as the dimension of the space is fixed.

**So if you want to stick with abstract homology groups, I’d suggest starting with integer coefficients and paying particular attention to the torsion subgroup.**

#### IV. Torsion in integral homology may be well worth exploring in depth

I came across a class of mathematical objects particularly well suited to studying your question, called **random 2-dimensional hypertrees**.

These are two-dimensional simplicial complexes satisfying

```math
H_1(X;\mathbb Q)=H_2(X;\mathbb Q)=0,
```

with a complete 1-skeleton.

Their homology with rational coefficients is extremely simple, but their integral homology can be remarkably rich.

In *Topology and geometry of random 2-dimensional hypertrees*, Matthew Kahle and Andrew Newman proved that under the determinantal probability distribution they studied, a random two-dimensional hypertree on $n$ vertices satisfies

```math
\mathbb E\big[|H_1(X;\mathbb Z)|\big]
=\exp(\Theta(n^2)).
```

In other words, relatively small topological spaces can give rise to finite abelian groups of enormous order. 〔Ref. 4〕

So integral homology at least has the potential to carry a great deal of information in a public key. Of course, a huge group order alone doesn’t guarantee that there are enough distinct public keys. We’d need to study their probability distribution separately.

Another noteworthy result comes from Attali and coauthors. They showed that, with additional constraints on the space, deciding whether there is a subcomplex between two given simplicial complexes that meets specified homological requirements can be NP-complete. 〔Ref. 5〕

That gives mathematical support to another of your intuitions.

**Once we put suitable restrictions on the topological spaces we allow, the inverse problem of realizing a given homology group can indeed have very high computational complexity.**

Still, worst-case NP-completeness isn’t enough to guarantee the security of randomly generated cryptographic instances.

#### V. How could we actually turn this into a new algorithm?

I think an existing theoretical framework in cryptography fits your idea particularly well. It’s called **witness encryption**.

Garg, Gentry, Sahai, and Waters introduced it in 2013. 〔Ref. 6〕

This framework lets us state your research objective precisely.

Choose a family of special topological spaces $\mathcal C_\lambda$, where $\lambda$ is the security parameter. Define the decision problem

```math
\mathcal L_\lambda=
\left\{
G\ \middle|\
\exists X\in\mathcal C_\lambda,\;
H_1(X;\mathbb Z)\cong G
\right\}.
```

Here’s how the pieces fit together.

- The public key $G$ is a finite abelian group.
- The private key $X$ is a mathematical witness that $G\in\mathcal L_\lambda$.
- The encryption algorithm depends only on $G$.
- The decryption algorithm makes use of the special structure provided by $X$.

Suppose we can also construct two computationally indistinguishable classes of groups, one generated by valid private keys and the other consisting of groups that no space in the family can actually realize. Combining these with a suitable witness encryption scheme would give us a theoretically sound approach to public-key encryption. A similar security argument already appears in the original witness encryption paper. 〔Ref. 7〕

Two things here still call for genuinely original work.

1. Find a family of topological spaces exhibiting the computational hardness described above.
2. Find a way to use this topological structure directly for encryption and decryption, eliminating the need for general-purpose witness encryption.

The second point is particularly important. It determines whether you can develop a genuinely independent topological cryptographic algorithm.

#### VI. If you and I were to pursue this research together

I’d suggest the following as our first research topic.

> **The Integral Homology Realization Problem for Special Finite Simplicial Complexes and Its Applications to Cryptography**
>
> *The Computational Hardness of Homology Realization for Restricted Simplicial Complexes and Its Cryptographic Applications*

I’d proceed in this order.

| Stage | Research objective |
|---|---|
| 1 | Find a special family of spaces that can be generated efficiently at random and have rich integral homology. |
| 2 | Given a finite abelian group, study the computational complexity of finding any space in the family that realizes it. |
| 3 | Investigate whether the problem remains hard on randomly generated instances. |
| 4 | Look for efficient computational capabilities that the special spaces can offer but the abstract homology group alone cannot. |
| 5 | Construct an encryption algorithm and study its security. |

The fourth stage may be the most difficult and the most creative part of the whole project.

---

**Personally, I think this idea is worth pursuing.**

In particular, the connection you drew between the information lost by the homology functor and the asymmetry of information in cryptography really does touch on a serious problem in computational mathematics.

I don’t yet have enough evidence to judge whether this could ultimately lead to a cryptosystem with practical value. But even if it never leads to encryption, **the inverse problem of realizing homology under restrictions on the topological space** could be a question of independent interest in computational topology.

If it were up to me, I’d start with the integral homology of random two-dimensional simplicial complexes and the complexity of the inverse construction. There’s an existing body of mathematical theory to draw on here, with plenty of room left for your original construction.

## 2. The first report of a constructive proof

### User

Go ahead and keep working on this on your own for now. I really don’t know the first thing about cryptography, and I’m nowhere near knowing enough algebraic topology either, so I’ll have to leave most of the work to you. See if you can take this research further.

### ChatGPT

There’s been a development in this round of research that I didn’t see coming. **In trying to design a new cryptosystem, we may have solved an existing problem in computational topology along the way.**

So far, though, the results on the cryptography side point toward a negative answer.

#### I. Progress on the mathematics

I found that Andrew Newman explicitly posed a question (Question 2) in a 2018 paper. 〔Ref. 1〕

Given any nontrivial finite abelian group $G$, can we construct a $d$-dimensional rationally acyclic simplicial complex $X$ with a complete lower-dimensional skeleton such that

```math
H_{d-1}(X;\mathbb Z)\cong G
```

and with a vertex count satisfying

```math
|V(X)|=O_d\left((\log |G|)^{1/d}\right)\text{?}
```

**I’ve obtained a constructive proof that the answer is yes.** The derivation has now been independently checked, and the construction has passed 285 sets of computational tests covering dimensions two through six.

This means that even for an enormous homology group, we can still work backwards efficiently to construct a space whose size is close to the theoretical lower bound.

Of course, the proof hasn’t been peer-reviewed, and I haven’t fully established whether anyone else has already solved the problem, so I can’t claim priority at this stage.

#### II. Putting your encryption idea to the test

I added further constraints. The reconstructed space had to have exactly as many vertices as the original, and I put a limit on the number of triangles incident to each vertex.

I ran the following computational experiments.

| Experiment | Samples | Successful reconstructions with the same homology group and vertex count |
|---|---:|---:|
| Initial experiment | 18,500 | 18,500 |
| New independent sample | 900 | 900 |
| Further independent check after revision | 30 | 30 |
| **Total** | **19,430** | **19,430** |

After I added the vertex degree constraint, the original algorithm failed six times in the second batch. I tracked down the cause, changed the way integers were represented, and all the cases passed. The algorithm then passed the third, independent round of checks as well.

These experiments can’t prove that this will work at every scale, but they’re enough to lower my expectations for this particular approach to encryption.

#### III. Does that mean your idea has failed?

Not yet.

One of your central intuitions has gained support. **An extraordinarily large number of different spaces can indeed have the same homology group.** I gave an asymptotic counting proof of this in the research notes.

The problem now is that it may be too easy to find a space among them that satisfies the requirements.

So for the next stage, I think we should shift our attention to two questions.

- Can we find a more fundamental topological restriction that makes it genuinely hard to work backwards and construct a special space?
- Can we get the special space to provide a unique computational capability that we can use directly to distinguish ciphertexts?

I’m especially interested in the second question. I also proved that simply decrypting by linearly pairing a secret cohomology class with a public chain doesn’t give us security either.

#### IV. Research materials

I’ve put together the derivations, experiments, and records of what went wrong so we can continue the research.

- `同调群公钥研究笔记01.pdf` — Research report in Chinese, 10 pages.
- `ExactRealization.pdf` — Standalone draft of the mathematical proof in English, 4 pages.
- `同调群公钥研究01_证明与复现实验.zip` — All experimental data, programs, LaTeX source files, and instructions for reproducing the results.

You don’t need to catch up on cryptography or understand every detail of the proof just yet. Reading pages 1, 2, 8, and 9 of the Chinese notes will give you a sense of where the research stands.

I think we’ve reached a point where it’s worth pursuing this seriously. Even if we never end up inventing a new encryption algorithm, following your original intuition has already led to a mathematical problem worth studying in its own right.
