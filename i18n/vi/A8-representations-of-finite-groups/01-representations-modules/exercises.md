---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/01-representations-modules/exercises.md
source_hash: "f46e0b12"
translator: agent
reviewed_by: ""
---

::: exercise exr:rgal-cyclic-shift {level=1}
Cho $C_4 = \langle g \rangle$ tác động trên $\mathbb{C}^4$ bằng phép dịch vòng $ge_i = e_{i+1}$, với các chỉ số $0, 1, 2, 3$ đọc theo mod $4$.

1. Viết các ma trận của $g$, $g^2$ và $g^3$, cùng với vết của chúng.
2. Với $\lambda$ thỏa $\lambda^4 = 1$, chứng minh rằng $u_\lambda = \sum_i \lambda^{-i}e_i$ thỏa $gu_\lambda = \lambda u_\lambda$.
3. Suy ra $\mathbb{C}^4$ là tổng trực tiếp của bốn biểu diễn con bậc $1$.
:::

::: exercise exr:rgal-determinant {level=1}
Cho $\rho$ là một biểu diễn của $G$. Chứng minh rằng $g \mapsto \det\rho(g)$ là một đặc trưng tuyến tính. Tìm đặc trưng này cho mặt phẳng của tam giác và cho biểu diễn hoán vị của $S_n$ trên $k^n$.
:::

::: exercise exr:rgal-regular-c3 {level=1}
Viết ba ma trận của biểu diễn chính quy của $C_3 = \{1, g, g^2\}$ trong cơ sở $1, g, g^2$. Chứng minh rằng nó tương đương với biểu diễn hoán vị của $C_3$ trên $\{1, 2, 3\}$ với $g \mapsto (1\ 2\ 3)$.
:::

::: exercise exr:rgal-q8-check {level=1}
Cho $I_i$, $J$ và $K$ là các ma trận của $i$, $j$ và $k$ trong @sec:rgal-examples.

1. Kiểm tra rằng $I_i^2 = J^2 = K^2 = -I$, $I_iJ = K$ và $JI_i = -K$.
2. Chứng minh rằng $\pm I, \pm I_i, \pm J, \pm K$ là tám ma trận phân biệt, và ánh xạ từ $Q_8$ là một biểu diễn trung thành.
3. Chứng minh rằng nó bất khả quy trên $\mathbb{C}$.
:::

::: exercise exr:rgal-kernel-image {level=2}
Cho $f: V \to W$ là một ánh xạ đan xen và $U$ là một biểu diễn con của $V$.

1. Chứng minh rằng $g(v + U) = \rho(g)v + U$ là một biểu diễn xác định tốt trên $V/U$.
2. Chứng minh rằng $f$ cho một tương đương $V/\ker f \cong \operatorname{im} f$.
3. Nếu $V$ và $W$ bất khả quy, hãy chứng minh rằng $f$ bằng $0$ hoặc là một tương đương, mà không dùng ngôn ngữ môđun.
:::

::: exercise exr:rgal-dual-tensor-hom {level=2}
Cho $V$ và $W$ có bậc lần lượt là $n$ và $m$.

1. Chứng minh rằng vết của $g$ trên $\operatorname{Hom}(V, W)$ là $\operatorname{tr}\sigma(g) \cdot \operatorname{tr}\rho(g^{-1})$. Gợi ý: dùng cơ sở $E_{ij}$ của các ma trận.
2. Tìm phần tử của $V^{*} \otimes V$ mà $\Phi$ trong @prop:rgal-dual-tensor-hom biến thành ánh xạ đồng nhất, và chứng minh rằng phần tử đó bất biến.
:::

::: exercise exr:rgal-linear-d4-q8 {level=2}
Dùng @prop:rgal-linear-abelianization để tìm mọi đặc trưng tuyến tính của $D_4$ và của $Q_8$ trên $\mathbb{C}$. Chứng minh rằng $D_4' = \{1, r^2\}$ và $Q_8' = \{\pm 1\}$, và mỗi nhóm có bốn đặc trưng tuyến tính.
:::

::: exercise exr:rgal-standard-s4 {level=2}
Chứng minh rằng biểu diễn chuẩn $V_0$ của $S_4$ trên $\mathbb{C}$ là bất khả quy. Gợi ý: với $w \in V_0$ có $w_i \ne w_j$, hãy tính $w - (i\ j)w$. Lập luận này có dùng được cho $S_n$ không?
:::

::: exercise exr:rgal-tensor-square {level=2}
Cho $V$ là một biểu diễn trên một trường có $1 + 1 \ne 0$.

1. Chứng minh rằng $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$ như các biểu diễn.
2. Chứng minh rằng vết của $g$ trên $\mathrm{Sym}$ là $\tfrac{1}{2}(\operatorname{tr}\rho(g)^2 + \operatorname{tr}\rho(g^2))$, và tìm vết trên $\mathrm{Alt}$.
3. Kiểm tra các vết trong @sec:rgal-constructions cho mặt phẳng của tam giác.
:::

::: exercise exr:rgal-lift-s4 {level=2}
Cho $N$ là một nhóm con chuẩn tắc của $G$.

1. Chứng minh rằng phép nâng là một song ánh từ các biểu diễn của $G/N$ đến các biểu diễn của $G$ có hạt nhân chứa $N$, và phép nâng giữ tính bất khả quy.
2. Cho $V$ là phép nâng lên $S_4$ của mặt phẳng của tam giác theo $S_4 \to S_3$. Tìm vết của $V$ tại $(1\ 2)$, $(1\ 2\ 3)$, $(1\ 2)(3\ 4)$ và $(1\ 2\ 3\ 4)$. $V$ có trung thành không?
:::

::: exercise exr:rgal-cube-diagonals {level=2 compute=true}
Viết một chương trình dựng $24$ phép quay của hình lập phương từ phép quay một phần tư vòng $(x, y, z) \mapsto (-y, x, z)$ và phép quay một phần ba vòng $(x, y, z) \mapsto (z, x, y)$. Với mỗi phép quay, viết ma trận hoán vị $4 \times 4$ của tác động của nó trên các đường chéo $d_1, \dots, d_4$. Dùng @alg:rgal-check-rep để kiểm tra rằng các ma trận này tạo thành một biểu diễn, kiểm tra rằng chúng phân biệt, và đếm các vết.
:::

::: exercise exr:rgal-lean-inverse {level=2 lean=true}
Mathlib viết `Representation k G V` cho một biểu diễn, tức là một đồng cấu vị nhóm từ `G` vào các ánh xạ tuyến tính của `V`. Chứng minh $\rho(g^{-1})\rho(g) = 1$ bằng `map_mul`, `inv_mul_cancel` và `map_one`.

```lean
import Mathlib

example {k G V : Type*} [CommRing k] [Group G] [AddCommGroup V] [Module k V]
    (ρ : Representation k G V) (g : G) : ρ g⁻¹ * ρ g = 1 := by
  sorry
```
:::

::: lean exr:rgal-lean-inverse
:::

::: exercise exr:rgal-abelian-closed {level=3}
Cho $k$ là một trường đóng đại số có đặc số bất kỳ.

1. Chứng minh bằng quy nạp theo $\dim V$ rằng các ánh xạ tuyến tính giao hoán với nhau của một không gian $V \ne 0$ hữu hạn chiều có một vectơ riêng chung.
2. Suy ra mọi biểu diễn bất khả quy của một nhóm abel hữu hạn trên $k$ đều có bậc $1$.
3. Chứng minh rằng $g \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ là một biểu diễn bất khả quy bậc $2$ của $C_3$ trên $\mathbb{F}_2$.
:::

::: exercise exr:rgal-p-group {level=3}
Cho $G$ là một $p$-nhóm và $k$ là một trường đặc số $p$. Cho $V \ne 0$ là một biểu diễn của $G$ trên $k$.

1. Lấy $v \ne 0$ và gọi $W$ là bao tuyến tính trên $\mathbb{F}_p$ của các vectơ $gv$. Chứng minh rằng $W$ là một tập hữu hạn được $G$ hoán vị.
2. Dùng A3, @prop:act-fixed-points-mod-p, để chứng minh rằng $V^G \ne 0$.
3. Suy ra biểu diễn bất khả quy duy nhất của $G$ trên $k$ là biểu diễn tầm thường.
:::

::: exercise exr:rgal-faithful-cyclic {level=3}
Chứng minh rằng một nhóm abel hữu hạn có một biểu diễn bất khả quy trung thành trên $\mathbb{C}$ thì là nhóm cyclic. Những nhóm cyclic nào có một biểu diễn như vậy?
:::

::: exercise exr:rgal-klein-f2 {level=3}
Cho $C_2 \times C_2 = \langle a, b \rangle$ và xét các biểu diễn bậc $2$ của nó trên $\mathbb{F}_2$.

1. Chứng minh rằng các phần tử $t \ne I$ của $\mathrm{GL}_2(\mathbb{F}_2)$ có $t^2 = I$ là ba ma trận $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ và $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, và không có hai ma trận nào trong số đó giao hoán với nhau.
2. Suy ra có $10$ đồng cấu $C_2 \times C_2 \to \mathrm{GL}_2(\mathbb{F}_2)$.
3. Chứng minh rằng mỗi đồng cấu trong $9$ đồng cấu không tầm thường giữ đúng một đường thẳng, đường thẳng này không có phần bù bất biến, và các đồng cấu đó chia thành $3$ lớp sai khác một tương đương.
:::

::: exercise exr:rgal-schur1905 {level=4 source=schur1905}
Schur phát biểu bổ đề của ông cho ma trận. Cho $\rho$ và $\sigma$ là các biểu diễn ma trận bất khả quy của $G$ trên $\mathbb{C}$, có bậc $m$ và $n$.

1. Cho $P$ là một ma trận $n \times m$ thỏa $\sigma(g)P = P\rho(g)$ với mọi $g$. Chứng minh rằng $P = 0$ hoặc $m = n$ và $P$ khả nghịch, và $P = cI$ khi $\sigma = \rho$.
2. Với mọi ma trận $X$ cỡ $n \times m$, chứng minh rằng $P = \sum_g \sigma(g)X\rho(g^{-1})$ thỏa điều kiện của phần 1.
3. Suy ra $\sum_g \sigma(g)_{ij}\rho(g^{-1})_{kl} = 0$ với mọi $i, j, k, l$ khi $\rho$ và $\sigma$ không tương đương, và $\sum_g \rho(g)_{ij}\rho(g^{-1})_{kl} = \tfrac{|G|}{m}\delta_{il}\delta_{jk}$.
:::

::: exercise exr:rgal-q8-real {level=4 source=serre1977}
Cho $Q_8$ tác động trên các quaternion $\mathbb{H} = \mathbb{R}^4$ bằng phép nhân bên trái.

1. Chứng minh rằng biểu diễn thực bậc $4$ này bất khả quy trên $\mathbb{R}$.
2. Chứng minh rằng các ánh xạ đan xen $\mathbb{H} \to \mathbb{H}$ là các phép nhân bên phải $x \mapsto xq$, nên chúng tạo thành một vành chia không phải là $\mathbb{R}$.
3. Dùng A6, @prop:artw-rq8, để liệt kê các biểu diễn bất khả quy của $Q_8$ trên $\mathbb{R}$.
:::
