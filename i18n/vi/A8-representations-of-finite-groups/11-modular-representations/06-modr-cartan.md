---
title: "Môđun xạ ảnh và ma trận Cartan"
source: content/A8-representations-of-finite-groups/11-modular-representations/06-modr-cartan.md
source_hash: "085ab59d"
translator: agent
reviewed_by: ""
---

A6 đã gặp các môđun không phân tích được chính của một vành Artin (@def:jrad-principal-indecomposable) và đã nói rằng với $k[G]$, chúng là các môđun xạ ảnh của lý thuyết này. Ở đây ta dùng chúng.

## Các môđun không phân tích được chính

Theo @prop:jrad-pim-simple, mỗi $S_j$ là đỉnh $P_j/JP_j$ của một môđun không phân tích được chính $P_j = k[G]e$, duy nhất nếu không kể đẳng cấu. Vì $k[G]/J \cong \bigoplus_j S_j^{n_j}$ với $n_j = \dim S_j$ (@cor:artw-closed), các lũy đẳng được nâng lên cho ta
$$ k[G] \cong P_1^{n_1} \oplus \dots \oplus P_l^{n_l} . $$
Mỗi $P_j$ là một hạng tử trực tiếp của $k[G]$, nên nó xạ ảnh. Lấy số chiều hai vế, $|G| = \sum_j n_j\dim P_j$.

::: definition def:modr-cartan (Ma trận Cartan) {lean="none: định nghĩa đếm các nhân tử hợp thành của các module xạ ảnh không phân tích được, mà Mathlib chưa có các số đếm như vậy cho biểu diễn, nên định nghĩa được để lại cho một lượt sau"}
Cho $c_{ij}$ là số lần $S_i$ xuất hiện như một nhân tử hợp thành của $P_j$. Ta gọi **ma trận Cartan của một đại số nhóm** $k[G]$ là ma trận $l \times l$ $C = (c_{ij})$. Các phần tử của nó là các bất biến Cartan.
:::

Vậy $\dim P_j = \sum_i c_{ij}n_i$, và $c_{jj} \ge 1$.

::: theorem thm:modr-cdc (Luật thuận nghịch Brauer) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
$C = D^{\mathsf T}D$. Nói riêng, $C$ đối xứng.
:::

Ta chỉ chứng minh điều này khi $p \nmid |G|$. Khi đó $k[G]$ nửa đơn, nên $J = 0$ và $P_j = S_j$. Vậy $C = I$, và $D^{\mathsf T}D = I$ theo @cor:modr-coprime. Trường hợp tổng quát nâng mỗi $P_j$ thành một dàn trên $R$ và đếm theo hai cách [@serre1977, Part III]. @exr:modr-reciprocity phác thảo chứng minh này.

## Các ví dụ

Với $C_p$, môđun không phân tích được chính duy nhất là $k[G] = J_p$, với $p$ nhân tử tầm thường. Vậy $C = (p)$. Ma trận $D$ là một cột gồm $p$ phần tử $1$, và $D^{\mathsf T}D = (p)$.

Với $S_3$ tại $p = 2$, @sec:modr-indecomposable đã tìm được $k[G] = P_1 \oplus V_0^2$, với $P_1$ có số chiều $2$ và hai nhân tử tầm thường. Vậy $P_{V_0} = V_0$, và $C = \operatorname{diag}(2, 1)$.

Với $S_3$ tại $p = 3$, đặt $s = (1\,2)$. Khi đó $e = -(1 + s)$ là một lũy đẳng, vì $(1 + s)^2 = 2(1 + s)$. Môđun $k[G]e$ có cơ sở gồm các $ge$ với $g$ chạy trên một hệ đại diện các lớp kề của $\langle s \rangle$. Vậy nó là môđun hoán vị $k^3$ của @sec:modr-opening. Các môđun con của nó tạo thành một xích với các thương $1$, $\operatorname{sgn}$ và $1$, nên nó không phân tích được với đỉnh $1$. Vậy $P_1 = k^3$, và $P_{\operatorname{sgn}} = P_1 \otimes \operatorname{sgn}$. Điều này cho
$$ C_{S_3, 3} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}, \qquad \det C = 3 , $$
và $D^{\mathsf T}D$ cũng bằng như vậy với ma trận $D_{S_3, 3}$ của @prop:modr-small.

Với $S_4$ tại $p = 2$, @thm:modr-cdc và $D_{S_4, 2}$ cho ma trận của @fig:modr-cartan:
$$ C_{S_4, 2} = \begin{pmatrix} 4 & 2 \\ 2 & 3 \end{pmatrix}, \qquad \det C = 8 . $$
Khi đó $\dim P_1 = 4 + 2 \cdot 2 = 8$ và $\dim P_{V_0} = 2 + 3 \cdot 2 = 8$, và $1 \cdot 8 + 2 \cdot 8 = 24$. Với $S_4$ tại $p = 3$, $\det C = 3$, và mỗi $P_j$ có số chiều $3$, nên $\sum_j n_j \dim P_j = 3(1 + 1 + 3 + 3) = 24$.

::: figure fig:modr-cartan {fig=a8-modr-cartan width=0.9}
Tích $D^{\mathsf T}D$ với $S_4$ tại $p = 2$. Phần tử $4$ đếm bốn hàng có số $1$ ở cột thứ nhất, và phần tử $2$ đếm các hàng có số $1$ ở cả hai cột.
:::

Trong mỗi ví dụ ở đây, $\det C$ là một lũy thừa của $p$. Gói tìm được $\det C = 16$ và $9$ với $S_5$ tại $p = 2$ và $3$.

::: check chk:modr-cartan
1. Hãy tìm $C$ với $C_2 \times C_2$ tại $p = 2$.
2. Hãy dùng $C_{S_3, 2}$ để tìm $\dim P_1$ và $\dim P_{V_0}$, và kiểm tra rằng $|G| = \sum_j n_j\dim P_j$.
3. Hãy tìm $C$ với $S_4$ tại $p = 3$ từ $D_{S_4, 3}$.
:::
