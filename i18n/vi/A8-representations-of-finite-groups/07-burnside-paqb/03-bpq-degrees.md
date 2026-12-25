---
title: "Bậc chia hết cấp"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/03-bpq-degrees.md
source_hash: "b818191a"
translator: agent
reviewed_by: ""
---

Các bậc của $S_4$ là $1, 1, 2, 3, 3$, và mỗi bậc chia hết $24$. Các bậc của $A_5$ là $1, 3, 3, 4, 5$, và mỗi bậc chia hết $60$. Mục này chứng minh rằng điều này luôn xảy ra. Chứng minh chia hệ thức trực giao cho $\chi(1)$, và nó cần thêm một họ số nguyên đại số nữa: các giá trị của các đặc trưng trung tâm.

## Đặc trưng trung tâm

Cho $\chi \in \operatorname{Irr}(G)$, và cho $C$ là một lớp với tổng lớp $z_C$ (@prop:chor-class-sums). Theo @def:chor-central-character, $z_C$ tác động trên biểu diễn của $\chi$ như vô hướng $\omega_\chi(z_C)$. Ta viết $\omega_\chi(C)$ cho vô hướng này. Với $g \in C$,
$$ \omega_\chi(C) = \frac{|C|\,\chi(g)}{\chi(1)} . $$

::: proposition prop:bpq-central-integral (Đặc trưng trung tâm là nguyên) {lean="none: chứng minh cần đặc trưng tâm của một biểu diễn bất khả quy trên các tổng lớp của đại số nhóm, phần này dài và được để lại cho một lượt sau"}
Cho $\chi \in \operatorname{Irr}(G)$. Với mỗi lớp $C$ của $G$, $\omega_\chi(C)$ là một số nguyên đại số.
:::

::: proof
Gọi $M$ là $\mathbb{Z}$-bao tuyến tính của hữu hạn số $\omega_\chi(E)$, với mọi lớp $E$. Lớp của $1$ có tổng lớp $1$, tác động như ánh xạ đồng nhất, nên $1 = \omega_\chi(\{1\}) \in M$. Theo @prop:chor-class-sums, $z_Cz_E = \sum_F a_{CEF}z_F$ với các số nguyên $a_{CEF}$. Ánh xạ $\omega_\chi$ là một đồng cấu đại số, nên
$$ \omega_\chi(C)\,\omega_\chi(E) = \sum_F a_{CEF}\,\omega_\chi(F) \in M . $$
Vậy $\omega_\chi(C)M \subseteq M$, và phần 3 của @prop:bpq-module-criterion áp dụng được.
:::

Với $S_4$ mọi giá trị $\omega_\chi(C)$ đều là số nguyên (@fig:bpq-central). Chẳng hạn, $\chi_2 = 2, 0, 2, -1, 0$ cho $\omega_{\chi_2} = 8 \cdot (-1)/2 = -4$ trên lớp của $(1\ 2\ 3)$. Các giá trị này không nhất thiết hữu tỉ. Với $A_5$, đặc trưng $\chi_3$ bậc $3$ cho $\omega_{\chi_3} = 12\varphi/3 = 2 + 2\sqrt 5$ trên lớp $K$ của Chương 4, và số này là một nghiệm của $x^2 - 4x - 16$.

::: figure fig:bpq-central {fig=a8-bpq-central width=0.95}
Bên trái: bảng của $S_4$, với các cỡ lớp $1, 6, 3, 8, 6$ ở trên các cột. Bên phải: các đặc trưng trung tâm $\omega_\chi(C) = |C|\chi(g)/\chi(1)$. Mỗi ô bên phải là một số nguyên, và mỗi hàng bên phải bắt đầu bằng $1$.
:::

## Định lý

::: theorem thm:bpq-degree-divides (Bậc chia hết cấp) {lean="none: chứng minh cần đặc trưng tâm của một biểu diễn bất khả quy trên các tổng lớp của đại số nhóm, phần này dài và được để lại cho một lượt sau"}
Với mỗi $\chi \in \operatorname{Irr}(G)$, bậc $\chi(1)$ chia hết $|G|$.
:::

::: proof
Cho $C_1, \dots, C_r$ là các lớp, với $g_k \in C_k$. Vì $\langle \chi, \chi \rangle = 1$ (@thm:chor-orthogonality),
$$ |G| = \sum_{g \in G}\chi(g)\overline{\chi(g)} = \sum_{k=1}^r |C_k|\,\chi(g_k)\overline{\chi(g_k)} . $$
Chia cho $\chi(1)$:
$$ \frac{|G|}{\chi(1)} = \sum_{k=1}^r \omega_\chi(C_k)\,\overline{\chi(g_k)} . $$
Mỗi $\omega_\chi(C_k)$ là một số nguyên đại số theo @prop:bpq-central-integral. Mỗi $\overline{\chi(g_k)} = \chi(g_k^{-1})$ cũng vậy theo @prop:bpq-character-values. Vậy tổng là một số nguyên đại số theo @thm:bpq-ring. Nó hữu tỉ, nên nó là một số nguyên theo @prop:bpq-rational.
:::

Phép kiểm tra @alg:ctab-check của Chương 4 kiểm tra tính chia hết này cho mỗi bảng mà nó dựng. Một cận chặt hơn thay $|G|$ bằng chỉ số của tâm.

::: corollary cor:bpq-center-degree (Bậc chia hết chỉ số của tâm) {lean="none: chứng minh cần đặc trưng tâm của một biểu diễn bất khả quy trên các tổng lớp của đại số nhóm, phần này dài và được để lại cho một lượt sau"}
Với mỗi $\chi \in \operatorname{Irr}(G)$, bậc $\chi(1)$ chia hết $[G : Z(G)]$.
:::

Ở đây ta phát biểu điều này mà không chứng minh. Chứng minh của nó áp dụng @thm:bpq-degree-divides cho các lũy thừa tensor của $\chi$, xem như các đặc trưng của các nhóm $G \times \dots \times G$, và @exr:bpq-tate thực hiện điều đó [@serre1977, Section 6.5]. Với $D_4$ và $Q_8$ chỉ số là $8/2 = 4$, và bậc $2$ chia hết nó. Với $\mathrm{GL}_2(\mathbb{F}_3)$ tâm là $\{\pm I\}$ với chỉ số $24$, và các bậc $1, 2, 3, 4$ chia hết $24$.

## Nhóm cấp $p^2$ và $p^3$

::: corollary cor:bpq-order-p2 (Nhóm cấp p bình phương và p lập phương)
Cho $p$ là một số nguyên tố.

1. Một nhóm cấp $p^2$ là nhóm abel.
2. Một nhóm cấp $p^3$ không abel có $p^2$ đặc trưng tuyến tính và $p - 1$ đặc trưng bất khả quy bậc $p$.
:::

::: proof
Cho $|G| = p^n$ với $n \le 3$. Mỗi bậc chia hết $p^n$ theo @thm:bpq-degree-divides, và $\chi(1)^2 \le |G|$ theo @cor:chor-sum-squares. Theo @prop:rgal-linear-abelianization và @thm:rgal-abelian-degree-one, số $\ell$ các đặc trưng tuyến tính là $[G : G']$, là một lũy thừa của $p$.

1. Với $n = 2$ mỗi bậc là $1$ hoặc $p$. Một đặc trưng bậc $p$ cùng đặc trưng tầm thường sẽ cho $1 + p^2 > |G|$ trong @cor:chor-sum-squares. Vậy mọi bậc đều là $1$, $\ell = |G|$, và $G' = 1$.
2. Với $n = 3$ mỗi bậc là $1$ hoặc $p$, vì $p^4 > p^3$. Giả sử có $k$ đặc trưng bậc $p$, khi đó $p^3 = \ell + kp^2$. Vì $G$ không abel, $G' \ne 1$ và $\ell < p^3$. Vậy $k \ge 1$, và $\ell = p^3 - kp^2$ là một bội của $p^2$ nhỏ hơn $p^3$. Vậy $\ell = p^2$ và $k = p - 1$.
:::

::: lean cor:bpq-order-p2
:::

A3 đã chứng minh phần 1 bằng tâm (A3, @cor:act-order-p-squared). Với $p = 2$, phần 2 cho các bậc $1, 1, 1, 1, 2$ của $D_4$ và của $Q_8$.

Với $p = 3$, phần 2 cho $9$ đặc trưng tuyến tính và $2$ đặc trưng bậc $3$, và $9 + 2 \cdot 9 = 27$. Một ví dụ là nhóm các ma trận tam giác trên cỡ $3 \times 3$ trên $\mathbb{F}_3$ có $1$ trên đường chéo. Tâm của nó gồm các ma trận chỉ khác $I$ ở phần tử góc, nên nó có cấp $3$ và chỉ số $9$. Bậc $3$ chia hết $9$, đúng như @cor:bpq-center-degree đòi hỏi. Cho $\chi$ có bậc $3$. Theo @cor:rgal-center-scalar, mỗi $z$ trong tâm tác động như một vô hướng, nên $|\chi(z)|^2 = 9$. Ba phần tử của tâm cho $3 \cdot 9 = 27 = |G|$ trong $|G|\langle \chi, \chi \rangle = \sum_g |\chi(g)|^2$. Vậy $\chi$ bằng $0$ ngoài tâm.

Phép thử bậc loại bỏ một số danh sách bậc mà tổng bình phương cho phép. Với một nhóm cấp $20$, danh sách $1, 1, 3, 3$ có tổng bình phương $20$, nhưng $3 \nmid 20$. Vậy không có nhóm cấp $20$ nào có các bậc này. Danh sách $1, 1, 1, 1, 4$ vượt qua cả hai phép thử, và nhóm $F_{20}$ của Mục 7.6 có các bậc này.

::: check chk:bpq-degrees
1. Tính $\omega_\chi(C)$ với $\chi_4 = 4, 0, 1, -1, -1$ của $A_5$ trên năm lớp của nó, có cỡ $1, 15, 20, 12, 12$.
2. Một nhóm cấp $12$ có thể có một đặc trưng bất khả quy bậc $3$ không? Bậc $4$ thì sao?
3. Cho $|G| = 4|Z(G)|$. Các đặc trưng bất khả quy của nó có thể có những bậc nào?
:::
