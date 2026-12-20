---
title: Bài tập
source: content/A6-modules/14-morita-equivalence/exercises.md
source_hash: "2fb8eb3d"
translator: agent
reviewed_by: ""
---

::: exercise exr:mrt-simple-modules {level=1}
Dùng @thm:mrt-matrix để chứng minh rằng $M_3(\mathbb{Q})$ chỉ có một môđun trái đơn, sai khác đẳng cấu. Sau đó tìm mọi iđêan trái của $M_3(\mathbb{Q})$ là môđun đơn khi xem như môđun trái.
:::

::: exercise exr:mrt-center-matrix {level=1}
Tìm tâm của $M_n(\mathbb{Z})$ bằng cách tính trực tiếp với các ma trận đơn vị cơ sở, và so sánh kết quả với @thm:mrt-center.
:::

::: exercise exr:mrt-z2-columns {level=1}
Chứng minh rằng môđun cột $\mathbb{Z}^2$ trên $M_2(\mathbb{Z})$ là một môđun sinh xạ ảnh với vành tự đồng cấu $\mathbb{Z}$, và nó không tự do.
:::

::: exercise exr:mrt-count-f3 {level=1}
Cho $N$ là tập các ma trận $2 \times 3$ trên $\mathbb{F}_3$, một môđun trái trên $M_2(\mathbb{F}_3)$ qua $X \mapsto AX$. $N$ có bao nhiêu môđun con?
:::

::: exercise exr:mrt-two-units {level=2}
Cho $R$ là một vành và $e = E_{11} + E_{22}$ trong $S = M_3(R)$. Chứng minh rằng $e$ là lũy đẳng đầy đủ và $eSe \cong M_2(R)$, do đó $M_3(R) \sim M_2(R)$. Ta được $M_2(R)$-môđun nào từ môđun cột $R^3$?
:::

::: exercise exr:mrt-basic-product {level=2}
Tìm vành cơ bản của $M_2(k) \times M_3(k)$ với $k$ là một trường, bằng một lũy đẳng $e$ như trong @thm:mrt-basic.
:::

::: exercise exr:mrt-k-kk {level=2}
Không dùng tâm, hãy chứng minh rằng một trường $k$ và $k \times k$ không tương đương Morita với nhau. Hãy đếm số môđun đơn sai khác đẳng cấu.
:::

::: exercise exr:mrt-z6 {level=2}
Cho $R = \mathbb{Z}/6$. Chứng minh rằng $\mathbb{Z}/2$ là một $R$-môđun xạ ảnh hữu hạn sinh nhưng không phải là môđun sinh. Tìm mọi môđun sinh xạ ảnh của $R$ sai khác đẳng cấu, và tìm vành $\operatorname{End}_R(P)^{\mathrm{op}}$ với $P = \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$.
:::

::: exercise exr:mrt-t3 {level=2}
Cho $\Lambda = T_3(k)$ là vành các ma trận tam giác trên cỡ $3 \times 3$ trên một trường $k$. Tính $\Lambda e\Lambda$ với $e = E_{11}$, $E_{22}$, $E_{33}$ và $E_{11} + E_{33}$. Những tổng nào của các $E_{ii}$ là đầy đủ? $\Lambda$ có phải là vành cơ bản không?
:::

::: exercise exr:mrt-converse {level=3}
Cho $F \colon R\text{-Mod} \to S\text{-Mod}$ là một tương đương với nghịch đảo $G$, và đặt $P = G(S)$. Chứng minh rằng $P$ là một môđun sinh xạ ảnh, rằng $\operatorname{End}_R(P)^{\mathrm{op}} \cong S$, và rằng $F \cong \operatorname{Hom}_R(P, -)$.
:::

::: exercise exr:mrt-artinian {level=3}
Chứng minh rằng “Artin trái” và “Noether trái” là các tính chất bất biến Morita của vành.
:::

::: exercise exr:mrt-local {level=3}
Cho $R$ là một vành địa phương. Chứng minh rằng, sai khác đẳng cấu, các vành tương đương Morita với $R$ chính là các vành $M_n(R)$ với $n \geq 1$.
:::

::: exercise exr:mrt-trace {level=3}
Iđêan vết $\tau(P)$ của một $R$-môđun trái $P$ là tổng các ảnh của mọi ánh xạ $P \to R$.

1. Chứng minh rằng $\tau(P)$ là một iđêan hai phía, và $P$ là môđun sinh khi và chỉ khi $\tau(P) = R$.
2. Chứng minh rằng $\tau(P)P = P$ khi $P$ xạ ảnh.
3. Tìm $\tau(\mathbb{Z}/2)$ trên $\mathbb{Z}/6$.
:::

::: exercise exr:mrt-basic-unique {level=3}
Cho $R$ là vành Artin trái. Chứng minh rằng, sai khác đẳng cấu, vành $eRe$ của @thm:mrt-basic không phụ thuộc vào cách chọn các $e_i$ và các $i_j$. Sau đó chứng minh rằng các vành Artin trái tương đương Morita với nhau có các vành cơ bản đẳng cấu.
:::

::: exercise exr:mrt-morita1958 {level=4 source=morita1958}
Bài báo năm 1958 của Morita chứng minh rằng song môđun của một tương đương là môđun sinh xạ ảnh ở cả hai phía. Cho $P$ là một môđun sinh xạ ảnh của $R\text{-Mod}$ và $S = \operatorname{End}_R(P)^{\mathrm{op}}$.

1. Chứng minh rằng $P$ là một môđun sinh xạ ảnh khi xem như $S$-môđun phải.
2. Chứng minh rằng $r \mapsto (p \mapsto rp)$ là một đẳng cấu vành $R \to \operatorname{End}_S(P_S)$.
:::

::: exercise exr:mrt-bass1968 {level=4 source=bass1968}
Cuốn sách năm 1968 của Bass mô tả một tương đương bằng một cặp song môđun. Cho $P$ là một môđun sinh xạ ảnh của $R\text{-Mod}$, $S = \operatorname{End}_R(P)^{\mathrm{op}}$ và $Q = \operatorname{Hom}_R(P, R)$, một $(S, R)$-song môđun với $(sf)(p) = f(p \cdot s)$ và $(fr)(p) = f(p)r$.

1. Chứng minh rằng $p \otimes f \mapsto f(p)$ là một đẳng cấu $P \otimes_S Q \to R$ của các $(R, R)$-song môđun.
2. Chứng minh rằng $f \otimes p \mapsto (x \mapsto f(x)p)$ là một đẳng cấu $Q \otimes_R P \to S$ của các $(S, S)$-song môđun.
3. Suy ra $Q \otimes_R -$ là một tương đương nghịch đảo của $P \otimes_S -$.
:::

::: exercise exr:mrt-compute-basic {level=2 compute=true}
Với một số nguyên tố $p$ và các cỡ $n_1, \dots, n_r$, đặt $R = M_{n_1}(\mathbb{F}_p) \times \dots \times M_{n_r}(\mathbb{F}_p)$, xem như các ma trận chéo khối, và cho $e$ có đúng một số $1$ trong mỗi khối. Với $p = 2$ và các cỡ $(2, 2, 3)$, $p = 3$ với $(1, 2, 2)$, và $p = 5$ với $(3, 1, 1, 2)$, hãy tìm $\dim R$, $\dim ReR$ và $\dim eRe$ bằng một chương trình, chẳng hạn `BasicAlgebra` của `examples/A6/morita`. Giải thích vì sao $\dim eRe = r$, và vì sao chương trình phải từ chối $e = 1$ khi có một $n_i > 1$.
:::

::: exercise exr:mrt-lean {level=1 lean=true}
Trong Mathlib, `Matrix.single i j c` là ma trận có phần tử $c$ ở vị trí $(i, j)$ và $0$ ở mọi vị trí khác, và `IsIdempotentElem a` nói rằng $a \cdot a = a$. Chứng minh rằng $E_{11}$ là một lũy đẳng của $M_2(\mathbb{Q})$.

```lean
example : IsIdempotentElem (Matrix.single (0 : Fin 2) (0 : Fin 2) (1 : ℚ)) := by
  sorry
```
:::
