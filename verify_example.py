"""Verify the d = 2, G = Z/5Z example using only the Python standard library.
复核文末 d = 2、G = Z/5Z 的算例。只用 Python 标准库。加 --lang zh 可显示中文。
"""

from argparse import ArgumentParser
from itertools import combinations, count
from math import prod


def boundary(face):
    """Traverse the triangle, reversing an edge to represent a minus sign.
    沿三角形的边界走一圈，用反向边表示负号。
    """
    a, b, c = face
    return (b, c), (c, a), (a, b)


def edge(pair):
    """Index each undirected edge by its endpoints in increasing order.
    同一条无向边一律用较小顶点在前的数对作索引。
    """
    return tuple(sorted(pair))


def abs_det(matrix):
    """Euclidean elimination by row swaps and integer row additions preserves |det|.
    用辗转相除法逐列消元。交换行、添减整数倍行都保持行列式绝对值。
    """
    a = [row[:] for row in matrix]
    for j in range(len(a)):
        for i in range(j + 1, len(a)):
            while a[i][j]:
                q = a[j][j] // a[i][j]
                a[j], a[i] = a[i], [x - q * y for x, y in zip(a[j], a[i])]
    return abs(prod(row[i] for i, row in enumerate(a)))


def main(lang="en"):
    def check(condition, en, zh):
        if not condition:
            raise ValueError(zh if lang == "zh" else en)

    # In binary, 5 is 101. Each tuple sums to zero. Repeated terms use distinct edges.
    # 5 的二进制为 101。每个元组之和为零，重复的项分别占一条边。
    relations = [
        ("u1", "-u0"), ("w1", "-u0", "-u0"), ("v1", "-w1"),
        ("u2", "-u1"), ("w2", "-v1", "-v1"), ("v2", "-w2", "-u2"),
        ("v2",),
    ]
    # With only three layers, no vertices merge. Reserve 0 for the root.
    # 本例只有三层，着色不会合并任何顶点。编号 0 留给根。
    labels = count(1)
    generators = {
        name: (next(labels), next(labels))
        for name in ("u0", "u1", "w1", "v1", "u2", "w2", "v2")
    }
    kept = set(generators.values())
    triangles = []
    unused = []

    for terms in relations:
        face = (next(labels), next(labels), next(labels))
        triangles.append(face)
        sides = boundary(face)
        unused.extend(sides[len(terms):])
        for term, side in zip(terms, sides):
            start = generators[term.lstrip("-")]
            end = side[::-1] if term.startswith("-") else side
            middle = (next(labels), next(labels))
            # Replace one endpoint at a time. 每次替换一个端点。
            # (p,r) -> (q,r) -> (q,s)
            for (p, r), (q, s) in ((start, middle), (middle, end)):
                triangles.extend([(p, q, r), (q, r, s)])
                kept.update([edge((q, r)), edge((q, s))])
                unused.extend([(p, q), (r, s)])

    vertices = sorted({v for face in triangles for v in face})
    check(len(vertices) == 67, "Wrong number of non-root vertices", "非根顶点数有误")
    check(len(kept) == len(triangles) == 71,
          "Wrong number of retained edges or triangles", "保留边数或三角形数有误")
    check(all(len(set(t)) == 3 for t in triangles),
          "Degenerate triangle", "出现退化三角形")
    check(len(set(map(frozenset, triangles))) == len(triangles),
          "Duplicate triangle", "三角形重复")
    dropped = set(map(edge, unused))
    # Each of 16 occurrences uses four such edges, with another 5 in relation triangles.
    # 16 次变量出现各用 4 条待消去的边，关系三角形另有 5 条。
    check(len(dropped) == 69,
          "Expected 69 distinct edges to eliminate before completion",
          "补全骨架前应有 69 条互异的待消去边")
    check(len(dropped) == len(unused) and kept.isdisjoint(dropped),
          "Unexpected overlap of edges", "侧面意外交叠")

    # Each triangle containing the root gives a unit column. Remove it and its row.
    # 补全一维骨架。每个含根三角形贡献一个单位列，可直接消去对应行和列。
    rooted = [(0, a, b) for a, b in combinations(vertices, 2) if (a, b) not in kept]
    check(len(rooted) == 2140,
          "Wrong number of triangles containing the root", "含根三角形数有误")
    rows = {e: i for i, e in enumerate(sorted(kept))}
    matrix = [[0] * len(triangles) for _ in rows]
    for j, face in enumerate(triangles):
        for a, b in boundary(face):
            e = edge((a, b))
            if e in rows:
                matrix[rows[e]][j] = 1 if a < b else -1

    det = abs_det(matrix)
    check(det == 5, "Unexpected absolute determinant", "行列式绝对值与文中结论不符")
    # A nonzero determinant gives zero kernel. The cokernel has prime order 5.
    # 方阵行列式非零，核为零。余核的阶为素数 5，故为循环群。
    if lang == "zh":
        print(f"非根顶点 {len(vertices)} 个，含根三角形 {len(rooted)} 个")
        print(f"约简矩阵 {len(rows)} x {len(triangles)}，|det| = {det}")
        print("H_2(X; Z) = 0，H_1(X; Z) 同构于 Z/5Z")
    else:
        print(f"{len(vertices)} non-root vertices, {len(rooted)} triangles containing the root")
        print(f"Reduced matrix {len(rows)} x {len(triangles)}, |det| = {det}")
        print("H_2(X; Z) = 0, H_1(X; Z) is isomorphic to Z/5Z")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("en", "zh"), default="en")
    main(parser.parse_args().lang)
