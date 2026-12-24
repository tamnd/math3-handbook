---
title: "Hạt nhân và nhóm con chuẩn tắc"
source: content/A8-representations-of-finite-groups/04-character-tables/03-ctab-kernels.md
source_hash: "52eb4f73"
translator: agent
reviewed_by: ""
---

## Hạt nhân của một đặc trưng

Một biểu diễn $\rho$ có một hạt nhân $\ker\rho$, là một nhóm con chuẩn tắc của $G$. Đặc trưng tìm ra hạt nhân này mà không cần các ma trận.

::: definition def:ctab-kernel (Hạt nhân của đặc trưng)
**Hạt nhân của đặc trưng** $\chi$ của $G$ là $\ker\chi = \{g \in G : \chi(g) = \chi(1)\}$. Một đặc trưng là trung thành nếu hạt nhân của nó là $\{1\}$.
:::

::: lean def:ctab-kernel
:::

::: proposition prop:ctab-kernel (Hạt nhân được đọc từ hàng)
Cho $\chi$ là đặc trưng của một biểu diễn $\rho$.

1. $\ker\chi = \ker\rho$. Đặc biệt, $\ker\chi$ là một nhóm con chuẩn tắc, và nó là một hợp của các lớp.
2. Nếu $\chi = \sum_i a_i\chi_i$ với các đặc trưng bất khả quy $\chi_i$ và các số nguyên $a_i > 0$, thì $\ker\chi = \bigcap_i \ker\chi_i$.
:::

::: proof
1. Nếu $\rho(g) = I$ thì $\chi(g) = \operatorname{tr} I = \chi(1)$. Ngược lại, cho $\chi(g) = \chi(1)$. Khi đó $|\chi(g)| = \chi(1)$, nên $\rho(g) = cI$ với một vô hướng $c$ theo phần 4 của @prop:chor-basic. Lấy vết hai vế cho $c\chi(1) = \chi(1)$, nên $c = 1$ và $\rho(g) = I$. Phần này cũng là @exr:chor-kernel.
2. Theo định lý Maschke, $\rho$ tương đương với tổng trực tiếp của $a_i$ bản sao của một biểu diễn $\rho_i$ có đặc trưng $\chi_i$, với mỗi $i$. Một ma trận chéo khối bằng $I$ đúng khi mỗi khối bằng $I$. Vậy $\ker\rho = \bigcap_i \ker\rho_i$, và phần 1 biến điều này thành khẳng định.
:::

::: lean prop:ctab-kernel
:::

Hàng của $\chi$ trong bảng cho thấy các lớp mà tại đó $\chi$ nhận giá trị $\chi(1)$. Hợp của các lớp này là $\ker\chi$, và tổng cỡ của chúng là $|\ker\chi|$. Với $S_4$, hàng $\chi_2 = 2, 0, 2, -1, 0$ nhận giá trị $2$ tại các lớp của $1$ và của $(1\ 2)(3\ 4)$. Vậy $\ker\chi_2$ có $1 + 3 = 4$ phần tử. Đó là nhóm Klein $V_4$.

## Đặc trưng được nâng

Cho $N$ là một nhóm con chuẩn tắc của $G$, và cho $\pi: G \to G/N$ là ánh xạ thương. Một biểu diễn $\sigma$ của $G/N$ cho biểu diễn $\sigma \circ \pi$ của $G$.

::: definition def:ctab-lift (Nâng của đặc trưng)
**Nâng của đặc trưng** $\psi$ của $G/N$ lên $G$ là đặc trưng $\tilde{\chi} = \psi \circ \pi$, với $\tilde{\chi}(g) = \psi(gN)$.
:::

::: lean def:ctab-lift
:::

::: proposition prop:ctab-lift (Phép nâng là một song ánh) {lean="none: chứng minh cần việc một biểu diễn của G/N là bất khả quy đúng khi phép nâng của nó lên G là bất khả quy, điều này được để lại cho một lượt sau"}
Ánh xạ $\psi \mapsto \psi \circ \pi$ là một song ánh từ $\operatorname{Irr}(G/N)$ lên tập các $\chi \in \operatorname{Irr}(G)$ với $N \subseteq \ker\chi$. Nó giữ nguyên các bậc.
:::

::: proof
Với các hàm lớp $\psi, \psi'$ của $G/N$, mỗi lớp kề của $N$ có $|N|$ phần tử, nên
$$ \langle \psi \circ \pi, \psi' \circ \pi \rangle_G = \frac{1}{|G|}\sum_{g \in G}\psi(gN)\overline{\psi'(gN)} = \frac{|N|}{|G|}\sum_{gN \in G/N}\psi(gN)\overline{\psi'(gN)} = \langle \psi, \psi' \rangle_{G/N} . $$
Vậy các nâng của các đặc trưng bất khả quy của $G/N$ là trực chuẩn. Chúng bất khả quy theo @thm:chor-irreducibility, và đôi một phân biệt. Một nâng nhận giá trị $\psi(N) = \psi(1)$ trên $N$, nên hạt nhân của nó chứa $N$. Ngược lại, cho $\chi \in \operatorname{Irr}(G)$ có biểu diễn $\rho$, với $N \subseteq \ker\chi = \ker\rho$. Khi đó $\sigma(gN) = \rho(g)$ xác định tốt, và nó là một biểu diễn của $G/N$ với $\sigma \circ \pi = \rho$. Đặc trưng $\psi$ của nó nâng lên thành $\chi$, và $\langle \psi, \psi \rangle = \langle \chi, \chi \rangle = 1$, nên $\psi$ là bất khả quy.
:::

Vậy bảng của $G/N$ nằm bên trong bảng của $G$. Các hàng của nó là các hàng có hạt nhân chứa $N$. Hai lớp của $G$ nằm trong cùng một lớp của $G/N$ đúng khi các hàng này trùng nhau trên hai lớp đó, vì các lớp khác nhau của $G/N$ có các cột khác nhau (Mục 4.2). @exr:rgal-lift-s4 đã nâng mặt phẳng của $S_3$ lên $S_4$, và nâng đó là $\chi_2$.

## Nhóm con chuẩn tắc từ bảng

::: theorem thm:ctab-normal-subgroups (Nhóm con chuẩn tắc từ bảng) {lean="none: chứng minh cần việc giao các hạt nhân của các đặc trưng bất khả quy là nhóm con tầm thường, điều này dựa vào phân tích biểu diễn chính quy và được để lại cho một lượt sau"}
Các nhóm con chuẩn tắc của $G$ đúng là các giao $\bigcap_{\chi \in S}\ker\chi$ với các tập con $S \subseteq \operatorname{Irr}(G)$, trong đó giao rỗng được quy ước bằng $G$.
:::

::: proof
Mỗi $\ker\chi$ là chuẩn tắc, và một giao của các nhóm con chuẩn tắc là chuẩn tắc. Ngược lại, cho $N$ chuẩn tắc. Biểu diễn chính quy của $G/N$ là trung thành, vì $gN$ di chuyển vectơ cơ sở của $N$ trừ khi $gN = N$. Nâng của nó lên $G$ có hạt nhân $N$. Theo định lý Maschke, đặc trưng của nó là tổng của các đặc trưng bất khả quy của $G$ với các hệ số dương. Theo @prop:ctab-kernel, $N$ là giao của các hạt nhân của chúng.
:::

Bảng cho mỗi hạt nhân dưới dạng một hợp của các lớp, nên nó cho mọi nhóm con chuẩn tắc cùng cấp của nhóm con đó. Nó cũng cho biết nhóm con chuẩn tắc nào chứa nhóm con chuẩn tắc nào. @fig:ctab-kernels làm điều này cho $S_4$.

::: figure fig:ctab-kernels {fig=a8-ctab-kernels width=0.95}
Các nhóm con chuẩn tắc của $S_4$ từ bảng. Mỗi đặc trưng chỉ tới hạt nhân của nó: $1$ tới $S_4$, $\operatorname{sgn}$ tới $A_4$, $\chi_2$ tới $V_4$, và các đặc trưng trung thành $\chi_3$ và $\chi_3'$ tới $1$. Các giao không cho gì mới, nên $1 \subset V_4 \subset A_4 \subset S_4$ là tất cả các nhóm con chuẩn tắc, với các cấp $1, 4, 12, 24$.
:::

::: corollary cor:ctab-simple (Tính đơn từ bảng) {lean="none: chứng minh cần việc giao các hạt nhân của các đặc trưng bất khả quy là nhóm con tầm thường, điều này dựa vào phân tích biểu diễn chính quy và được để lại cho một lượt sau"}
Một nhóm $G \ne 1$ là đơn đúng khi mọi đặc trưng bất khả quy khác $1$ đều trung thành, tức là khi $\chi(g) \ne \chi(1)$ với mọi $\chi \ne 1$ và mọi $g \ne 1$.
:::

::: proof
Nếu mọi $\chi \ne 1$ đều trung thành, thì mọi giao của các hạt nhân là $1$ hoặc $G$, và @thm:ctab-normal-subgroups chỉ để lại hai nhóm con chuẩn tắc này. Nếu có $\chi \ne 1$ với $\ker\chi \ne 1$, thì $\ker\chi$ là một nhóm con chuẩn tắc khác $1$. Nó không phải là $G$, vì $\chi \ne 1$ và $\langle \chi, 1 \rangle = 0$.
:::

## Tâm và nhóm con dẫn xuất

Còn hai nhóm con nữa được đọc từ bảng. Nhóm con thứ nhất dùng các cột.

::: proposition prop:ctab-centre (Tâm từ bảng) {lean="none: chứng minh cần việc giao các hạt nhân của các đặc trưng bất khả quy là nhóm con tầm thường, điều này dựa vào phân tích biểu diễn chính quy và được để lại cho một lượt sau"}
Một phần tử $g$ thuộc $Z(G)$ đúng khi $|\chi(g)| = \chi(1)$ với mọi $\chi \in \operatorname{Irr}(G)$.
:::

::: proof
Theo phần 4 của @prop:chor-basic, $|\chi(g)|^2 \le \chi(1)^2$ với mỗi $\chi$. Cộng theo $\chi$ và dùng @thm:ctab-column-orthogonality cho cả hai vế:
$$ |C_G(g)| = \sum_\chi |\chi(g)|^2 \le \sum_\chi \chi(1)^2 = |G| . $$
Dấu bằng xảy ra đúng khi $|\chi(g)| = \chi(1)$ với mọi $\chi$. Nó cũng xảy ra đúng khi $C_G(g) = G$, tức là khi $g \in Z(G)$.
:::

Tâm cũng là hợp của các lớp có cỡ $1$, và cỡ các lớp đến từ các cột. Mệnh đề nói nhiều hơn thế: nếu $g$ nằm trong tâm, thì $\rho(g)$ là một vô hướng với mọi biểu diễn bất khả quy $\rho$, đó là @cor:rgal-center-scalar.

::: proposition prop:ctab-derived (Nhóm con dẫn xuất từ bảng) {lean="none: chứng minh cần việc giao các hạt nhân của các đặc trưng bất khả quy là nhóm con tầm thường, điều này dựa vào phân tích biểu diễn chính quy và được để lại cho một lượt sau"}
Nhóm con dẫn xuất là $G' = \bigcap_{\chi(1) = 1}\ker\chi$, giao lấy trên các đặc trưng tuyến tính. Chỉ số $|G : G'|$ là số các đặc trưng tuyến tính.
:::

::: proof
Theo @prop:rgal-linear-abelianization, mọi đặc trưng tuyến tính có $G'$ nằm trong hạt nhân, và phép nâng là một song ánh từ các đặc trưng tuyến tính của $G/G'$ lên các đặc trưng tuyến tính của $G$. Nhóm $G/G'$ là nhóm abel, nên mọi đặc trưng bất khả quy của nó đều tuyến tính theo @thm:rgal-abelian-degree-one, và có $|G/G'|$ đặc trưng như vậy theo @cor:chor-sum-squares. Điều này chứng minh phép đếm. Theo @thm:ctab-normal-subgroups áp dụng cho nhóm $G/G'$ và nhóm con chuẩn tắc $1$ của nó, các hạt nhân của các đặc trưng $\psi$ của $G/G'$ giao nhau tại $1$ (giao của tất cả chúng là $1$). Nếu $\chi = \psi \circ \pi$ thì $\ker\chi = \pi^{-1}(\ker\psi)$. Vậy các hạt nhân của các đặc trưng tuyến tính của $G$ giao nhau tại $\pi^{-1}(1) = G'$.
:::

Với $S_4$, các đặc trưng tuyến tính là $1$ và $\operatorname{sgn}$, nên $S_4' = A_4$ và $|S_4 : S_4'| = 2$. Hàng $\chi_3$ có $|\chi_3(g)| = 3$ chỉ tại $g = 1$, nên $Z(S_4) = 1$.

::: check chk:ctab-kernels
1. Đọc hạt nhân của $\operatorname{sgn} \cdot \chi_2$ trong $S_4$ từ bảng.
2. Những hàng nào của bảng của $S_4$ là nâng từ $S_4/V_4 \cong S_3$?
3. Chứng minh rằng một nhóm có một đặc trưng bất khả quy trung thành thì có tâm cyclic.
:::
