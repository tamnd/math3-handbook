---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/02-maschke/exercises.md
source_hash: "1e613d00"
translator: agent
reviewed_by: ""
---

::: exercise exr:msk-swap-average {level=1}
Cho $C_2 = \{1, s\}$ tác động trên $\mathbb{R}^2$ bằng phép đổi chỗ $s(x, y) = (y, x)$, và gọi $W$ là đường thẳng của $(1, 1)$.

1. Tìm phép chiếu $\pi$ lên $W$ dọc theo đường thẳng của $(1, 2)$.
2. Tính $\bar{\pi} = \frac{1}{2}(\pi + s\pi s)$, và kiểm tra rằng hạt nhân của nó là đường thẳng của $(1, -1)$.
:::

::: exercise exr:msk-nilpotent-f3 {level=1}
Trong $\mathbb{F}_3[C_3]$ với $C_3 = \{1, g, g^2\}$, đặt $N = 1 + g + g^2$. Chứng minh rằng $N^2 = 0$ và $gN = N$. Suy ra rằng đường thẳng của $N$ trong biểu diễn chính quy không có phần bù bất biến.
:::

::: exercise exr:msk-regular-invariants {level=1}
Cho $G$ tác động trên $k[G]$ bằng phép nhân bên trái. Chứng minh rằng các vectơ bất biến là các bội của $N = \sum_g g$, với mọi đặc số. Khi $\operatorname{char} k \nmid |G|$, hãy tìm $\rho(e)$ áp dụng vào $1$.
:::

::: exercise exr:msk-square-vertices {level=1}
Cho $D_4$ tác động trên $4$ đỉnh của một hình vuông. Đếm số đỉnh cố định của mỗi phần tử trong $8$ phần tử. Dùng các số đó để tìm số quỹ đạo trên các đỉnh và trên các cặp đỉnh có thứ tự. Suy ra rằng $\mathbb{C}^4$ là tổng của ba biểu diễn bất khả quy đôi một không tương đương.
:::

::: exercise exr:msk-converse-augmentation {level=2}
Giả sử $\operatorname{char} k = p$ chia hết $|G|$. Iđêan bổ sung $I = \ker\varepsilon$ là hạt nhân của $\varepsilon(\sum_g a_g g) = \sum_g a_g$. Hãy đưa ra một chứng minh thứ hai cho @prop:msk-converse bằng cách chứng minh rằng $I$ không có phần bù bất biến trong $k[G]$. Gợi ý: một phần bù là một đường thẳng trên đó mọi $g \in G$ tác động như ánh xạ đồng nhất.
:::

::: exercise exr:msk-invariants-dim {level=2}
Điền hai bước quanh @prop:msk-invariants-dim.

1. Cho $P$ là một phép chiếu của một không gian hữu hạn chiều. Chứng minh rằng $V = \operatorname{im} P \oplus \ker P$ và $\operatorname{tr} P = \operatorname{rank} P$ trong $k$.
2. Dùng @eq:msk-hom-dim và @prop:msk-diagonalizable để chứng minh rằng $\dim\operatorname{Hom}_G(V, W) = \dim\operatorname{Hom}_G(W, V)$ trên $\mathbb{C}$.
:::

::: exercise exr:msk-diagonalizable {level=2}
Hãy đưa ra một chứng minh thứ hai cho @prop:msk-diagonalizable: đưa $\rho$ về dạng unita và dùng định lý phổ cho các toán tử chuẩn tắc của A2, Chương 9. Sau đó chứng minh rằng khẳng định này sai đối với phép trượt trên $\mathbb{F}_2$ và đối với phép quay một góc $120^\circ$ trên $\mathbb{R}$.
:::

::: exercise exr:msk-unitary-subgroup {level=2}
Cho $G$ là một nhóm con hữu hạn của $GL_n(\mathbb{C})$. Chứng minh rằng có một ma trận khả nghịch $P$ với $PGP^{-1} \subseteq U(n)$, nhóm các ma trận unita. Phát biểu và chứng minh cùng kết quả đó cho một nhóm con hữu hạn của $GL_n(\mathbb{R})$ và nhóm trực giao $O(n)$.
:::

::: exercise exr:msk-integers {level=2}
Cho $\mathbb{Z}$ tác động trên $\mathbb{C}^2$ bởi $\rho(n) = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$.

1. Kiểm tra rằng $\rho$ là một biểu diễn, và tìm mọi đường thẳng bất biến.
2. Chứng minh rằng $\rho$ không hoàn toàn khả quy, và không có tích trong bất biến nào.
3. Bước nào của chứng minh @thm:msk-maschke không còn đúng?
:::

::: exercise exr:msk-c2-reps {level=2}
Giả sử $\operatorname{char} k \neq 2$ và $C_2 = \{1, g\}$. Đặt $e_{\pm} = \frac{1}{2}(1 \pm g)$.

1. Chứng minh rằng $e_+ + e_- = 1$, $e_+e_- = 0$ và $e_{\pm}^2 = e_{\pm}$.
2. Chứng minh rằng mọi biểu diễn $V$ đều là $V_+ \oplus V_-$, trong đó $g$ tác động như $\pm 1$ trên $V_{\pm}$.
3. Chứng minh rằng $k[C_2] \cong k \times k$ như các đại số.
:::

::: exercise exr:msk-s4-complement {level=2 compute=true}
Viết một chương trình dựng $24$ ma trận hoán vị của $S_4$ trên $\mathbb{Q}^4$. Đặt $\pi(x) = x_4(1, 1, 1, 1)$, phép chiếu lên đường thẳng của $(1, 1, 1, 1)$ dọc theo không gian sinh bởi $e_1, e_2, e_3$. Lấy trung bình $\pi$ trên $S_4$ bằng @alg:msk-complement, in ra $\bar{\pi}$, và kiểm tra rằng hạt nhân của nó là không gian $V_0$ gồm các vectơ có tổng bằng $0$.
:::

::: exercise exr:msk-lean {level=2 lean=true}
Mathlib phát biểu định lý Maschke cho một môđun `V` trên đại số nhóm `MonoidAlgebra k G`. Giả thiết `NeZero (Nat.card G : k)` nói rằng $|G| \neq 0$ trong $k$. Hãy chứng minh khẳng định bằng `MonoidAlgebra.Submodule.exists_isCompl`.

```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [Finite G] [NeZero (Nat.card G : k)]
    [AddCommGroup V] [Module (MonoidAlgebra k G) V] (p : Submodule (MonoidAlgebra k G) V) :
    ∃ q : Submodule (MonoidAlgebra k G) V, IsCompl p q := by
  sorry
```
:::

::: lean exr:msk-lean
:::

::: exercise exr:msk-regular-wedderburn {level=3}
Hãy đưa ra một chứng minh thứ hai cho @thm:msk-regular từ A6, @thm:artw-sum-of-squares. Chứng minh rằng $M_n(\mathbb{C})$, xem như một môđun trái trên chính nó, là tổng của $n$ bản sao của không gian cột $\mathbb{C}^n$. Chứng minh rằng các không gian cột của $r$ nhân tử là bất khả quy, đôi một không tương đương, và mọi biểu diễn bất khả quy đều là một trong số chúng.
:::

::: exercise exr:msk-maschke-hom {level=3}
Chứng minh định lý Maschke theo con đường của A6, @exr:ssm-maschke1899, bằng ngôn ngữ của @sec:msk-averaging. Cho $W \subseteq V$, và cho $q : V \to W$ là ánh xạ tuyến tính với $q|_W = \mathrm{id}_W$.

1. Chứng minh rằng phép thu hẹp $\operatorname{Hom}(V, W) \to \operatorname{End}(W)$ là một ánh xạ đan xen toàn ánh.
2. Áp dụng toán tử lấy trung bình của $\operatorname{Hom}(V, W)$ vào $q$. Chứng minh rằng kết quả là một ánh xạ đan xen bằng ánh xạ đồng nhất trên $W$, và nó bằng $\bar{\pi}$ của @eq:msk-average-projection.
:::

::: exercise exr:msk-multiplicity {level=3}
Cho $V$ và $V'$ là các biểu diễn trên $\mathbb{C}$, với các bội $m_i$ và $m'_i$ của biểu diễn bất khả quy $W_i$.

1. Chứng minh rằng $\dim\operatorname{Hom}_G(V, V') = \sum_i m_im'_i$.
2. Chứng minh rằng $V \cong V'$ đúng khi $\dim\operatorname{Hom}_G(W_i, V) = \dim\operatorname{Hom}_G(W_i, V')$ với mọi $i$.
3. Tìm $\dim\operatorname{End}_G(\mathbb{C}[G])$ theo các bậc.
:::

::: exercise exr:msk-quadrics {level=3}
Cho $S_3$ hoán vị $x_1, x_2, x_3$ trong không gian $6$ chiều các đa thức thuần nhất bậc $2$. Tìm các vết, các bội của biểu diễn tầm thường, biểu diễn dấu và biểu diễn mặt phẳng, và một cơ sở của mỗi thành phần đẳng hình.
:::

::: exercise exr:msk-maschke1899 {level=4 source=maschke1899}
Maschke phát biểu định lý của ông cho các ma trận có một khối hệ số bằng không. Cho $\rho(g) = \begin{pmatrix} A(g) & B(g) \\ 0 & D(g) \end{pmatrix}$ là một biểu diễn ma trận trên $\mathbb{C}$.

1. Chứng minh rằng $A$ và $D$ là các biểu diễn và $B(gh) = A(g)B(h) + B(g)D(h)$.
2. Đặt $X = \frac{1}{|G|}\sum_h B(h)D(h)^{-1}$. Chứng minh rằng $A(g)X - XD(g) = -B(g)$.
3. Suy ra rằng $P = \begin{pmatrix} I & -X \\ 0 & I \end{pmatrix}$ làm cho mọi $P\rho(g)P^{-1}$ có dạng chéo khối.
:::

::: exercise exr:msk-weyl-compact {level=4 source=weyl1925}
Gọi $T$ là nhóm đường tròn gồm các số phức có giá trị tuyệt đối $1$, và cho $\rho : T \to GL_n(\mathbb{C})$ là ánh xạ liên tục. Với một hàm liên tục $f$ trên $T$, đặt $\int f = \frac{1}{2\pi}\int_0^{2\pi} f(e^{i\theta})\,d\theta$.

1. Chứng minh rằng $\int f(zw)\,dz = \int f(z)\,dz$ với mỗi $w \in T$.
2. Lấy trung bình một tích trong bằng $\int$, và suy ra rằng $\rho$ hoàn toàn khả quy.
3. Chứng minh rằng mỗi biểu diễn liên tục bất khả quy của $T$ có bậc $1$.
4. Giải thích vì sao cùng phương pháp đó không áp dụng được cho $\mathbb{Z}$ trong @exr:msk-integers.
:::
