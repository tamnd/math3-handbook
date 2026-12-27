---
title: "Tâm của đại số nhóm"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/06-chor-centre.md
source_hash: "326c96a2"
translator: agent
reviewed_by: ""
---

Các hàm lớp trên $G$ có một bản sao song sinh bên trong đại số nhóm: các phần tử $\sum_g a_g g$ có hệ số không đổi trên các lớp. Mục này chỉ ra rằng chúng tạo thành tâm của $\mathbb{C}[G]$, và rằng các đặc trưng bất khả quy cho một cơ sở của tâm gồm các phần tử lũy đẳng.

::: proposition prop:chor-class-sums (Các tổng lớp) {lean="none: chứng minh cần tâm của đại số nhóm và cơ sở các tổng lớp của nó, điều mà Mathlib chưa mô tả, và được để lại cho một lượt sau"}
Với một lớp $C$ của $G$, **tổng lớp** là $z_C = \sum_{g \in C}g \in \mathbb{C}[G]$. Các tổng lớp tạo thành một cơ sở của tâm $Z(\mathbb{C}[G])$. Một tích $z_Cz_D$ là một tổng $\sum_E a_{CDE}z_E$ với các số nguyên $a_{CDE} \ge 0$.
:::

::: proof
Khẳng định thứ nhất là một phần của A6, @thm:artw-sum-of-squares. Ta nhắc lại chứng minh. Một phần tử $x = \sum_g a_g g$ nằm trong tâm đúng khi $hxh^{-1} = x$ với mọi $h \in G$, vì $G$ sinh ra $\mathbb{C}[G]$. Ta có $hxh^{-1} = \sum_g a_g\,hgh^{-1}$, nên $x$ nằm trong tâm đúng khi $a_{hgh^{-1}} = a_g$ với mọi $g, h$. Các $x$ này là các tổ hợp của các tổng lớp, và các tổng lớp độc lập, vì các lớp rời nhau. Với khẳng định thứ hai, $z_Cz_D = \sum_{x \in C, y \in D}xy$ nằm trong tâm và có hệ số trong $\mathbb{Z}_{\ge 0}$. Vậy hệ số $a_{CDE}$ của nó không đổi trên mỗi lớp $E$.
:::

Vậy $Z(\mathbb{C}[G])$ có số chiều $r$, số lớp, giống như $\mathcal{C}(G)$. Trong $S_3$, với $z_1 = 1$, $z_2$ là tổng của ba phép phản xạ và $z_3 = r + r^2$, ta được $z_3^2 = 2z_1 + z_3$, vì $r^2 \cdot r^2 = r$ và $r \cdot r = r^2$.

## Các phần tử lũy đẳng tâm

::: theorem thm:chor-central-idempotents (Các phần tử lũy đẳng tâm) {lean="none: chứng minh cần tâm của đại số nhóm và cơ sở các tổng lớp của nó, điều mà Mathlib chưa mô tả, và được để lại cho một lượt sau"}
Với $\chi \in \operatorname{Irr}(G)$, đặt
$$ e_\chi = \frac{\chi(1)}{|G|}\sum_{g \in G}\overline{\chi(g)}\,g. $$

1. $e_\chi$ nằm trong tâm của $\mathbb{C}[G]$.
2. Trên mỗi biểu diễn $V$, $e_\chi$ tác động như phép chiếu lên thành phần đẳng hình $V_\chi$, tổng của các biểu diễn con bất khả quy có đặc trưng $\chi$, dọc theo tổng của các thành phần đẳng hình còn lại.
3. $e_\chi e_\psi = 0$ với $\chi \ne \psi$, $e_\chi^2 = e_\chi$, và $\sum_{\chi \in \operatorname{Irr}(G)}e_\chi = 1$.
:::

::: proof
1. Hệ số $\overline{\chi(g)}$ không đổi trên các lớp, nên $e_\chi$ là một tổ hợp của các tổng lớp, và nó nằm trong tâm theo @prop:chor-class-sums.
2. Cho $W$ bất khả quy với đặc trưng $\psi$ và các ma trận $\sigma$. Phần tử $e_\chi$ giao hoán với mỗi $h \in G$, nên $\sigma(e_\chi)$ giao hoán với mỗi $\sigma(h)$. Theo A6, @prop:ssm-schur-closed, $\sigma(e_\chi) = cI$. Vết của nó là $c\psi(1) = \frac{\chi(1)}{|G|}\sum_g \overline{\chi(g)}\psi(g) = \chi(1)\langle \psi, \chi \rangle$. Theo @thm:chor-orthogonality, $c = 1$ khi $\psi = \chi$ và $c = 0$ trong trường hợp còn lại. Theo định lý Maschke (Chương 2), $V$ là tổng trực tiếp của các biểu diễn con bất khả quy, và $e_\chi$ là ánh xạ đồng nhất trên những biểu diễn con có đặc trưng $\chi$ và bằng $0$ trên các biểu diễn con còn lại. Tổng của chúng là $V_\chi$, và theo A6, @prop:ssm-isotypic, tổng này không phụ thuộc vào cách phân tích.
3. Theo phần 2, trên mỗi biểu diễn bất khả quy, các phần tử $e_\chi e_\psi$, $e_\chi^2 - e_\chi$ và $\sum_\chi e_\chi - 1$ tác động như $0$. Vậy chúng tác động như $0$ trên biểu diễn chính quy $\mathbb{C}[G]$, một tổng trực tiếp của các biểu diễn bất khả quy. Một phần tử $x$ tác động trên $\mathbb{C}[G]$ bằng phép nhân bên trái, và $x \cdot 1 = x$. Vậy một phần tử tác động như $0$ thì bằng $0$.
:::

Vậy $\mathbb{C}[G] = \bigoplus_\chi e_\chi\mathbb{C}[G]$, một tổng trực tiếp của các iđêan hai phía. Đây là các nhân tử $M_{n_i}(\mathbb{C})$ của A6, @thm:artw-sum-of-squares, và các $e_\chi$ là các phần tử đơn vị của chúng. Theo @cor:chor-regular, thành phần đẳng hình của $\chi$ trong $\mathbb{C}[G]$ có số chiều $\chi(1)^2$. Vết của $e_\chi$ trên $\mathbb{C}[G]$ xác nhận điều này: chỉ hệ số của $1$ đóng góp, và nó cho $\frac{\chi(1)}{|G|}\chi(1) \cdot |G| = \chi(1)^2$.

Với $S_3$,
$$ e_1 = \tfrac{1}{6}\textstyle\sum_g g, \qquad e_{\operatorname{sgn}} = \tfrac{1}{6}\textstyle\sum_g \operatorname{sgn}(g)\,g, \qquad e_\chi = \tfrac{1}{3}(2 - r - r^2). $$
Vì $r^3 = 1$, ta có $(2 - r - r^2)^2 = 6 - 3r - 3r^2$, nên $e_\chi^2 = e_\chi$. Trên mặt phẳng, $I + \rho(r) + \rho(r)^2 = 0$, vì các trị riêng của $\rho(r)$ là $\omega$ và $\bar\omega$, các nghiệm của $x^2 + x + 1$. Vậy $e_\chi$ tác động ở đó như $\frac{1}{3}(2I + I) = I$. Trên biểu diễn tầm thường, nó tác động như $\frac{1}{3}(2 - 1 - 1) = 0$. @fig:chor-idempotent cho thấy ba phần tử này trên biểu diễn chính quy.

::: figure fig:chor-idempotent {fig=a8-chor-idempotent width=0.95}
Ba phần tử lũy đẳng tâm của $\mathbb{C}[S_3]$ dưới dạng các ma trận cỡ $6 \times 6$ trên biểu diễn chính quy, trong một cơ sở đi theo các thành phần đẳng hình có số chiều $1$, $1$ và $4$. Mỗi phần tử tác động như ánh xạ đồng nhất trên một khối và như $0$ trên các khối còn lại, nên các hạng là $1$, $1$ và $4$, và tổng của ba ma trận bằng $I$.
:::

## Đặc trưng trung tâm

Cho $\chi \in \operatorname{Irr}(G)$ có biểu diễn $\rho$ trên $V$. Theo lập luận của phần 2, mỗi phần tử $z$ trong tâm tác động trên $V$ như một vô hướng.

::: definition def:chor-central-character (Đặc trưng trung tâm)
**Đặc trưng trung tâm** của $\chi \in \operatorname{Irr}(G)$ là ánh xạ $\omega_\chi: Z(\mathbb{C}[G]) \to \mathbb{C}$ với $\rho(z) = \omega_\chi(z)I$.
:::

::: lean def:chor-central-character
:::

Nó là một đồng cấu đại số, vì $\rho$ là một đồng cấu đại số. Lấy vết trong $\rho(z_C) = \omega_\chi(z_C)I$ cho $|C|\chi(g) = \chi(1)\omega_\chi(z_C)$ với $g \in C$, nên
$$ \omega_\chi(z_C) = \frac{|C|\,\chi(g)}{\chi(1)}. $$
Với $S_3$, trên $z_1, z_2, z_3$, đặc trưng tầm thường cho $1, 3, 2$, đặc trưng dấu cho $1, -3, 2$, và mặt phẳng cho $1, 0, -1$. Mỗi danh sách thỏa mãn $z_3^2 = 2z_1 + z_3$: với mặt phẳng, $(-1)^2 = 2 - 1$. Chương 7 chỉ ra rằng các giá trị này là số nguyên đại số, và rằng $\chi(1)$ chia hết $|G|$.

::: check chk:chor-centre
1. Tính $e_\chi$ với một đặc trưng tuyến tính $\chi$ của $C_n$, và vô hướng mà theo đó nó tác động trên đặc trưng $\psi$.
2. Vết của $e_\chi$ trên biểu diễn chính quy của $S_4$ bằng bao nhiêu khi $\chi = \chi_3$?
3. Tìm đặc trưng trung tâm của $\chi_2$ của $S_4$ trên tổng lớp của các phép chuyển vị.
:::
