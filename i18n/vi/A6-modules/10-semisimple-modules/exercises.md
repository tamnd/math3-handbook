---
title: Bài tập
source: content/A6-modules/10-semisimple-modules/exercises.md
source_hash: "e45111b7"
translator: agent
reviewed_by: ""
---

::: exercise exr:ssm-z12 {level=1}
1. Viết $\mathbb{Z}/12$ thành tổng của các $\mathbb{Z}$-môđun không phân tích được. Chứng minh rằng $\mathbb{Z}/4$ không phân tích được.
2. $\mathbb{Z}/12$ có nửa đơn không? Tìm đế của nó, và chứng minh rằng $(6)$ không có phần bù trong $\mathbb{Z}/12$.
3. Tìm các $\mathbb{Z}/12$-môđun đơn sai khác một đẳng cấu.
:::

::: exercise exr:ssm-char2 {level=1}
Cho $k$ là một trường và $M = k[x]/(x^2 - 1)$, xem như một $k[x]$-môđun. Chứng minh rằng $M$ nửa đơn khi $\operatorname{char} k \neq 2$, và tìm hai hạng tử đơn. Chứng minh rằng $M$ không nửa đơn khi $\operatorname{char} k = 2$.
:::

::: exercise exr:ssm-z36 {level=1}
Tìm đế của $\mathbb{Z}/36$ và của $\mathbb{Z}/6 \oplus \mathbb{Z}/36$. Viết mỗi đế thành tổng của các thành phần đẳng hình.
:::

::: exercise exr:ssm-which-simple {level=1}
Xác định môđun nào là đơn, và tìm vành tự đồng cấu của mỗi môđun đơn.

1. $\mathbb{Q}$ trên $\mathbb{Z}$, và $\mathbb{Q}$ trên $\mathbb{Q}$.
2. $k(t)$ trên trường $k(t)$, và $k(t)$ trên $k[t]$.
3. $\mathbb{R}^2$ trên $\mathbb{R}[x]$, với $x$ tác động như phép quay góc $\pi/3$.
:::

::: exercise exr:ssm-quaternion-matrix {level=2}
Cho $\mathbb{H}$ là các quaternion thực và $R = M_2(\mathbb{H})$.

1. Chứng minh rằng $\mathbb{H}^2$ là một $R$-môđun trái đơn. Số chiều thực của nó là bao nhiêu?
2. Tìm $\operatorname{End}_R(\mathbb{H}^2)$, và chứng minh rằng nó đẳng cấu với $\mathbb{H}$.
3. Tìm số chiều thực của $R$, và số bản sao của $\mathbb{H}^2$ trong ${}_R R$.
:::

::: exercise exr:ssm-q-c4 {level=2}
1. Viết $\mathbb{Q}[C_4]$ thành tích của các trường, và tìm số chiều của các môđun đơn của nó.
2. Làm tương tự cho $\mathbb{F}_3[C_4]$ và $\mathbb{F}_5[C_4]$.
3. Chứng minh rằng $\mathbb{F}_2[C_4] \cong \mathbb{F}_2[x]/((x+1)^4)$, và tìm đế của nó.
:::

::: exercise exr:ssm-f2-dim3 {level=2}
Phân loại các $\mathbb{F}_2[x]$-môđun nửa đơn có số chiều $3$ trên $\mathbb{F}_2$, sai khác một đẳng cấu. Chứng minh rằng có $8$ lớp, và cho một ma trận cho mỗi lớp.
:::

::: exercise exr:ssm-no-nilpotent-ideal {level=2}
Một iđêan trái $I$ là lũy linh khi $I^n = 0$ với một $n$ nào đó. Cho $R$ là một vành nửa đơn.

1. Cho $I$ là một iđêan trái của $R$. Chứng minh rằng $I = Re$ với một phần tử $e$ thỏa $e^2 = e$. Dùng một phần bù $J$ và viết $1 = e + f$ với $e \in I$ và $f \in J$.
2. Suy ra rằng $R$ không có iđêan trái lũy linh nào khác $0$.
3. Tìm một iđêan trái lũy linh của $T_2(k)$ và của $\mathbb{Z}/8$.
:::

::: exercise exr:ssm-submodules-count {level=2}
1. Cho $p$ là một số nguyên tố. Chứng minh rằng $(\mathbb{Z}/p)^2$ có đúng $p + 3$ môđun con.
2. Chứng minh rằng $\mathbb{Q}[C_6]$ có đúng $16$ môđun con, và mỗi môđun con là một iđêan.
:::

::: exercise exr:ssm-multiplicities {level=2}
Cho $M = \mathbb{Z}/6 \oplus \mathbb{Z}/10 \oplus \mathbb{Z}/15$. Viết $M$ thành tổng trực tiếp của các môđun đơn, và tìm các thành phần đẳng hình và các bội của nó. Kiểm tra @prop:ssm-multiplicity với $S = \mathbb{Z}/2$ bằng cách đếm các phần tử $v$ với $2v = 0$. Tìm cấp của $\operatorname{End}_{\mathbb{Z}}(M)$.
:::

::: exercise exr:ssm-real-blocks {level=3}
Cho $S_1 = \mathbb{R}[x]/(x^2 + 1)$ và $S_2 = \mathbb{R}[x]/(x - 1)$, và $M = S_1^2 \oplus S_2$, có số chiều thực $5$.

1. Viết ma trận $A$ của $x$ trên $M$ trong một cơ sở ghép từ các cơ sở $1, x$ của các hạng tử.
2. Dùng @thm:ssm-end-isotypic để chứng minh rằng $\operatorname{End}_{\mathbb{R}[x]}(M) \cong M_2(\mathbb{C}) \times \mathbb{R}$. Tìm số chiều thực của không gian các ma trận thực giao hoán với $A$.
3. Mô tả các ma trận này dưới dạng ma trận khối.
:::

::: exercise exr:ssm-c2xc2 {level=3}
Cho $G = C_2 \times C_2$ với các phần tử sinh $a$ và $b$.

1. Chứng minh rằng $\mathbb{F}_3[G] \cong \mathbb{F}_3^4$ như các vành. Dùng các phần tử $(1 \pm a)(1 \pm b)/4$.
2. Chứng minh rằng $\mathbb{F}_2[G]$ không nửa đơn, và đế của nó là đường thẳng sinh bởi $(1 + a)(1 + b)$.
:::

::: exercise exr:ssm-socle-essential {level=3}
Cho $M$ là một môđun có độ dài hữu hạn. Chứng minh rằng mỗi môđun con $N \neq 0$ của $M$ giao với $\operatorname{soc}(M)$ theo một môđun con khác $0$. Suy ra rằng một ánh xạ $f : M \to M'$ là đơn ánh khi thu hẹp của nó lên $\operatorname{soc}(M)$ là đơn ánh. Tìm một $\mathbb{Z}$-môđun $M \neq 0$ có đế bằng $0$.
:::

::: exercise exr:ssm-tensor-split {level=3}
Dùng @prop:tnsm-cc để chứng minh rằng $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ là một vành nửa đơn. Tìm các môđun đơn của nó, và so sánh với $\mathbb{R}$-đại số $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{R}[x]/(x^2)$.
:::

::: exercise exr:ssm-schur1905 {level=4 source=schur1905}
Schur đặt lý thuyết đặc trưng của nhóm trên nền bổ đề của ông [@schur1905]. Cho $G$ là một nhóm hữu hạn, $k = \mathbb{C}$, và $\rho : G \to \operatorname{GL}_n(\mathbb{C})$ là một đồng cấu sao cho $\mathbb{C}^n$ là một $\mathbb{C}[G]$-môđun đơn.

1. Cho $X$ là một ma trận $n \times n$ bất kỳ. Chứng minh rằng $\bar X = \sum_{g \in G} \rho(g) X \rho(g)^{-1}$ giao hoán với mỗi $\rho(h)$.
2. Dùng @prop:ssm-schur-closed để chứng minh rằng $\bar X = (|G| \operatorname{tr} X / n) I$.
3. Kiểm tra phần 2 cho nhóm $C_4$ tác động trên $\mathbb{C}^1$ qua $g \mapsto i$.
:::

::: exercise exr:ssm-maschke1899 {level=4 source=maschke1899}
Maschke chứng minh rằng mỗi biểu diễn của một nhóm hữu hạn trong đặc số $0$ là tổng của các biểu diễn đơn [@maschke1899]. Cho $G$ hữu hạn, $k$ là một trường với $|G| \neq 0$ trong $k$, $V$ là một $k[G]$-môđun, và $W$ là một môđun con.

1. Cho $\pi : V \to W$ là một phép chiếu $k$-tuyến tính lên $W$. Chứng minh rằng $\bar\pi = \frac{1}{|G|} \sum_{g \in G} g \pi g^{-1}$ là $k[G]$-tuyến tính, toàn ánh lên $W$, và bằng $\pi$ trên $W$.
2. Suy ra rằng $\ker \bar\pi$ là một phần bù của $W$, nên $V$ nửa đơn.
3. Với $G = C_2$, $k = \mathbb{F}_2$, $V = k[G]$ và $W$ là đường thẳng sinh bởi $1 + g$, chứng minh rằng phép lấy trung bình không thực hiện được, đúng như @prop:ssm-f2-c2 cho thấy.
:::

::: exercise exr:ssm-compute {level=2 compute=true}
Dùng `Dims` và `Test` của `examples/A6/semisimple`, hoặc một chương trình của riêng bạn theo @alg:ssm-cyclic và @alg:ssm-test.

1. Liệt kê số chiều của các hạng tử đơn của $\mathbb{Q}[C_n]$ với $n \leq 30$. Kiểm tra rằng số các hạng tử đó bằng số ước của $n$.
2. Liệt kê số hạng tử đơn của $\mathbb{F}_2[C_n]$ với các số lẻ $n \leq 21$. Với $n$ nào thì số đó bằng $2$?
3. Xác định ma trận $2 \times 2$ nào có các phần tử trong $\{0, 1\}$ cho một $V_A$ nửa đơn trên $\mathbb{Q}$.
:::

::: exercise exr:ssm-lean {level=2 lean=true}
Trong Mathlib, `IsSimpleModule R M` nói rằng $M$ là một $R$-môđun đơn. Hãy chứng minh bổ đề Schur ở dạng của @thm:ssm-schur: một ánh xạ khác $0$ giữa các môđun đơn là song ánh.

```lean
example {R M N : Type*} [Ring R] [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    [IsSimpleModule R M] [IsSimpleModule R N] (f : M →ₗ[R] N) (h : f ≠ 0) :
    Function.Bijective f := by
  sorry
```
:::
