---
title: Bài tập
source: content/A3-groups/11-free-groups/exercises.md
source_hash: "ed117d79"
translator: agent
reviewed_by: ""
---

::: exercise exr:pres-reduce-words {level=1}
Tìm dạng rút gọn của mỗi từ trong $F_2$, và cho biết từ nào bằng $1$.

1. $a b b^{-1} a^{-1} b$.
2. $a^{-1} b a b^{-1} b a^{-1} b^{-1} a$.
3. $a b a^{-1} b^{-1} b a b^{-1} a^{-1}$.
4. $(a b)^3 (b^{-1} a^{-1})^3$.
:::

::: exercise exr:pres-small-orders {level=1}
Tìm cấp của mỗi nhóm, và gọi tên nhóm đó.

1. $\langle a \mid a^6 \rangle$.
2. $\langle a, b \mid a^2, b^2, a b a^{-1} b^{-1} \rangle$.
3. $\langle a, b \mid a, b^3 \rangle$.
4. $\langle a, b \mid a^2, b, (ab)^2 \rangle$.
:::

::: exercise exr:pres-dihedral-check {level=1}
Trong $D_5$, cho $r$ là phép quay một góc $2\pi/5$ và $s$ là một phép phản xạ. Kiểm tra rằng $r^5 = e$, $s^2 = e$ và $(sr)^2 = e$, và viết phần tử $r s r^2 s r$ dưới dạng $r^m s^n$ với $0 \leq m < 5$ và $0 \leq n < 2$.
:::

::: exercise exr:pres-rank-count {level=1}
Dùng @eq:pres-schreier-rank. Hạng của một nhóm con có chỉ số 4 trong $F_2$, và của một nhóm con có chỉ số 2 trong $F_5$, là bao nhiêu? Chứng minh rằng $F_3$ không có nhóm con nào có chỉ số hữu hạn mà là tự do có hạng 4.
:::

::: exercise exr:pres-torsion-free {level=2}
Chứng minh rằng mọi phần tử $w \neq 1$ của một nhóm tự do $F(S)$ đều có cấp vô hạn. Viết từ rút gọn $w$ dưới dạng $u v u^{-1}$, với $u$ dài nhất có thể, và chứng minh rằng $v^m$ là rút gọn với mọi $m \geq 1$.
:::

::: exercise exr:pres-two-reflections {level=2}
Cho $n \geq 2$. Chứng minh rằng $\langle a, b \mid a^2, b^2, (ab)^n \rangle \cong D_n$, trong đó $D_2$ là nhóm cấp 4 của @exr:pres-small-orders. Dùng các phép phản xạ $s$ và $s r$ của $D_n$ cho cận dưới, và phần tử $ab$ cho cận trên.
:::

::: exercise exr:pres-quaternion {level=2}
Chứng minh rằng $Q_8 \cong \langle i, j \mid i^4, \ i^2 = j^2, \ j i j^{-1} = i^{-1} \rangle$. Dùng các hệ thức để viết mọi phần tử dưới dạng $i^m j^n$ với $0 \leq m < 4$ và $0 \leq n < 2$, và dùng định lý von Dyck cho cận dưới.
:::

::: exercise exr:pres-abelianize-free {level=2}
Chứng minh rằng nhóm abel hóa $F_n / F_n'$ của $F_n$ đẳng cấu với $\mathbb{Z}^n$. Dùng tính chất phổ dụng để có một đồng cấu $F_n \to \mathbb{Z}^n$, và tính chất phổ dụng của nhóm thương để có một đồng cấu theo chiều ngược lại.
:::

::: exercise exr:pres-tc-small {level=2}
Cho $G = \langle a, b \mid a^3, b^2, abab \rangle$. Chạy phương pháp Todd-Coxeter bằng tay trên $H = \langle a \rangle$. Tìm $[G : H]$ và $|G|$, và gọi tên $G$.
:::

::: exercise exr:pres-braid-center {level=2}
Trong $B_3$, đặt $\Delta = \sigma_1 \sigma_2 \sigma_1$. Chứng minh rằng $\Delta \sigma_1 = \sigma_2 \Delta$ và $\Delta \sigma_2 = \sigma_1 \Delta$. Suy ra rằng $\Delta^2 = (\sigma_1 \sigma_2)^3$ giao hoán với mọi phần tử của $B_3$, và rằng $\Delta^2 \neq e$.
:::

::: exercise exr:pres-compute {level=2 compute=true}
Dùng các hàm `Order` và `Enumerate` của gói `toddcoxeter`.

1. Tìm cấp của $\langle a, b \mid a^n, b^2, (ab)^2 \rangle$ với $n = 2, \dots, 8$, và so sánh với @exr:pres-two-reflections.
2. Tìm cấp của $\langle a, b \mid a^2, b^3, (ab)^7, (a b a^{-1} b^{-1})^4 \rangle$, và chỉ số của nhóm con $\langle b \rangle$ trong nó.
3. Chạy `Order` trên $\langle a, b \mid a^3, b^3, (ab)^3 \rangle$. Điều gì xảy ra?
:::

::: exercise exr:pres-universal-unique {level=3}
Cho $S$ là một tập, $G$ là một nhóm và $\iota : S \to G$ là một ánh xạ có tính chất của @thm:pres-universal: với mọi nhóm $K$ và mọi ánh xạ $f : S \to K$, có đúng một đồng cấu $\varphi : G \to K$ với $\varphi \circ \iota = f$. Chứng minh rằng có một đẳng cấu $F(S) \to G$ gửi mỗi $x \in S$ tới $\iota(x)$.
:::

::: exercise exr:pres-rank-abelianize {level=3}
Trình bày đầy đủ chứng minh thứ hai của @prop:pres-rank: nếu $F(S) \cong F(T)$ với $S$ và $T$ hữu hạn, thì $|S| = |T|$. Dùng @exr:pres-abelianize-free và @thm:fab-rank-invariant.
:::

::: exercise exr:pres-index-two {level=3}
Chứng minh rằng $F_2$ có đúng ba nhóm con có chỉ số 2. Với mỗi nhóm con, vẽ đồ thị Schreier, chọn một cây khung và tìm một cơ sở. Kiểm tra rằng mỗi nhóm con có hạng 3.
:::

::: exercise exr:pres-commutator-infinite {level=3}
Cho $N = F_2'$ là nhóm con hoán tử của $F_2$.

1. Chứng minh rằng $N$ là hạt nhân của đồng cấu $F_2 \to \mathbb{Z}^2$ với $a \mapsto (1, 0)$ và $b \mapsto (0, 1)$.
2. Chứng minh rằng đồ thị Schreier của $N$ là lưới ô vuông của @fig:pres-z2-cells: các đỉnh của nó là các điểm của $\mathbb{Z}^2$.
3. Dùng chứng minh của @prop:pres-schreier-index để chứng tỏ rằng $N$ là tự do với một cơ sở vô hạn, và suy ra rằng $N$ không hữu hạn sinh.
:::

::: exercise exr:pres-von-dyck {level=4 source=dyck1882}
Cho $G_n = \langle a, b \mid a^2, b^3, (ab)^n \rangle$.

1. Chứng minh rằng $G_2 \cong S_3$, $G_3 \cong A_4$, $G_4 \cong S_4$ và $G_5 \cong A_5$, với các cấp 6, 12, 24 và 60. Dùng phương pháp Todd-Coxeter trên $\langle b \rangle$ cho các cận trên.
2. Trong mặt phẳng phức, cho $\omega = e^{2\pi i/3}$, $\alpha(z) = 1 - z$ và $\beta(z) = \omega z$. Chứng minh rằng $a \mapsto \alpha$, $b \mapsto \beta$ xác định một đồng cấu từ $G_6$ tới nhóm các song ánh của $\mathbb{C}$, và rằng $G_6$ vô hạn.
:::

::: exercise exr:pres-schreier-transversal {level=4 source=schreier1927}
Cho $H$ là một nhóm con có chỉ số hữu hạn trong $F_k$. Một hệ đại diện Schreier là một tập $T$ các từ rút gọn, mỗi từ nằm trong một lớp kề phải của $H$, sao cho mọi phần đầu của một từ trong $T$ cũng nằm trong $T$.

1. Chứng minh rằng các từ $t_v$ của một cây khung, như trong @prop:pres-schreier-index, tạo thành một hệ đại diện Schreier.
2. Chứng minh rằng mọi hệ đại diện Schreier đều đến từ một cây khung theo cách này.
3. Với $t \in T$ và $x \in S$, gọi $\overline{tx}$ là phần tử của $T$ nằm trong lớp kề $H t x$. Chứng minh rằng các phần tử không tầm thường $t x (\overline{tx})^{-1}$ tạo thành một cơ sở của $H$.
:::

::: exercise exr:pres-tc-octahedral {level=4 source=toddcoxeter1936}
Cho $G = \langle a, b \mid a^2, b^3, (ab)^4 \rangle$. Chạy phương pháp Todd-Coxeter trên $H = \langle b \rangle$ và chứng minh rằng $[G : H] = 8$. Suy ra rằng $|G| = 24$. Chứng minh rằng $G$ đẳng cấu với nhóm các phép quay của hình lập phương, và rằng 8 lớp kề của $H$ tương ứng với 8 đỉnh của hình lập phương.
:::
