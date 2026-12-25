---
title: "Các hệ thức trực giao"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/03-chor-orthogonality.md
source_hash: "fa703a9d"
translator: agent
reviewed_by: ""
---

Các đặc trưng bất khả quy của $S_3$ là $1$, $\operatorname{sgn}$ và đặc trưng $2, 0, -1$ của mặt phẳng. Gán cho mỗi lớp trọng số bằng cỡ của nó, $1, 3, 2$, và lấy tích của các hàng. Khi đó $1 \cdot 1 + 3 \cdot (-1) + 2 \cdot 1 = 0$, và $1 \cdot 2 + 3 \cdot 0 + 2 \cdot (-1) = 0$. Mục này giải thích các số không ấy.

## Tích trong

::: definition def:chor-inner-product (Tích trong của các hàm lớp)
**Tích trong của các đặc trưng**, và tổng quát hơn của các hàm lớp $\varphi, \psi \in \mathcal{C}(G)$, là
$$ \langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_{g \in G}\varphi(g)\overline{\psi(g)}. $$
:::

::: lean def:chor-inner-product
:::

Đây là một tích trong Hermite trên $\mathcal{C}(G)$, vì $\langle \varphi, \varphi \rangle = \frac{1}{|G|}\sum_g |\varphi(g)|^2 > 0$ với $\varphi \ne 0$. Nó tuyến tính theo biến thứ nhất và tuyến tính liên hợp theo biến thứ hai. A2, @def:cip-hermitian-inner-product, đặt biến tuyến tính ở vị trí thứ hai, nên $\langle \varphi, \psi \rangle$ ở đây là $\langle \psi, \varphi \rangle$ ở đó. Với các lớp $C_1, \dots, C_r$ và $\varphi(C)$ là giá trị trên $C$,
$$ \langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_{k=1}^{r}|C_k|\,\varphi(C_k)\overline{\psi(C_k)}. $$
Với một đặc trưng $\psi$, ta có $\overline{\psi(g)} = \psi(g^{-1})$ theo @prop:chor-basic, nên $\langle \varphi, \psi \rangle = \frac{1}{|G|}\sum_g \varphi(g)\psi(g^{-1})$, một công thức không có liên hợp phức.

## Tính trực chuẩn

::: theorem thm:chor-orthogonality (Các hệ thức trực giao)
Cho $\chi$ và $\psi$ là đặc trưng của các biểu diễn bất khả quy $V$ và $W$ của $G$. Khi đó $\langle \chi, \chi \rangle = 1$, và $\langle \chi, \psi \rangle = 0$ khi $V$ và $W$ không tương đương. Đây là các **hệ thức trực giao**.
:::

::: proof
Cho $\rho$ và $\sigma$ là ma trận của $V$ và $W$ trong các cơ sở cố định, với các bậc $n$ và $m$. Với một ánh xạ tuyến tính $X: V \to W$, đặt
$$ X^{\circ} = \frac{1}{|G|}\sum_{g \in G}\sigma(g)X\rho(g)^{-1}. $$
Với $h \in G$, $\sigma(h)X^{\circ}\rho(h)^{-1} = \frac{1}{|G|}\sum_g \sigma(hg)X\rho(hg)^{-1} = X^{\circ}$, vì $hg$ chạy khắp $G$ khi $g$ chạy khắp nhóm. Vậy $X^{\circ}$ là một ánh xạ đan xen. Theo @thm:rgal-modules, $V$ và $W$ là các $\mathbb{C}[G]$-môđun đơn, và $X^{\circ}$ là một đồng cấu môđun.

Giả sử $V$ và $W$ không tương đương. Khi đó $X^{\circ} = 0$ theo bổ đề Schur, A6, @thm:ssm-schur. Lấy $X$ là ma trận đơn vị cơ sở $E_{kj}$, có $1$ ở vị trí $(k, j)$ và $0$ ở mọi chỗ khác. Hệ số $(i, l)$ của $X^{\circ}$ cho
$$ \frac{1}{|G|}\sum_{g}\sigma(g)_{ik}\,\rho(g^{-1})_{jl} = 0 \quad \text{for all } i, k, j, l. $$
Đặt $k = i$ và $l = j$, rồi cộng theo $i$ và $j$. Vế trái trở thành $\frac{1}{|G|}\sum_g \psi(g)\chi(g^{-1}) = \langle \psi, \chi \rangle$. Vậy $\langle \psi, \chi \rangle = 0$, và liên hợp phức của nó là $\langle \chi, \psi \rangle$ cũng bằng $0$.

Bây giờ cho $W = V$ và $\sigma = \rho$. Theo A6, @prop:ssm-schur-closed, $X^{\circ} = cI$ với một số $c$ nào đó, vì $\mathbb{C}$ đóng đại số. Mỗi số hạng của $X^{\circ}$ có vết $\operatorname{tr}X$, nên $nc = \operatorname{tr}X$. Với $X = E_{kj}$ điều này cho $X^{\circ} = \frac{\delta_{kj}}{n}I$, và hệ số $(i, l)$ cho
$$ \frac{1}{|G|}\sum_{g}\rho(g)_{ik}\,\rho(g^{-1})_{jl} = \frac{\delta_{kj}\delta_{il}}{n}. $$
Đặt $k = i$ và $l = j$, rồi cộng theo $i$ và $j$. Vế trái trở thành $\langle \chi, \chi \rangle$, và vế phải trở thành $\sum_{i, j}\delta_{ij}/n = n/n = 1$.
:::

::: lean thm:chor-orthogonality
:::

Chứng minh cho nhiều hơn định lý: chính các hệ số của ma trận cũng trực giao với nhau. @fig:chor-orthogonality kiểm tra định lý cho $S_3$. Chuẩn của đặc trưng của mặt phẳng là $\frac{1}{6}(1 \cdot 4 + 3 \cdot 0 + 2 \cdot 1) = 1$.

::: figure fig:chor-orthogonality {fig=a8-chor-orthogonality width=0.95}
Bên trái: các đặc trưng bất khả quy của $S_3$, viết thành các hàng trên các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$, với cỡ các lớp $1, 3, 2$ ở phía trên. Bên phải: ma trận các tích trong $\langle \chi_i, \chi_j \rangle$, mỗi tích trong là tổng của ba tích có trọng số là cỡ các lớp, rồi chia cho $6$. Đó là ma trận đơn vị.
:::

## Bội

Cũng phép lấy trung bình ấy cho số chiều của một không gian các ánh xạ đan xen.

::: proposition prop:chor-hom-dim (Số chiều của không gian các ánh xạ đan xen)
Với các biểu diễn $V$ và $W$ của $G$, $\dim \operatorname{Hom}_G(V, W) = \langle \chi_V, \chi_W \rangle = \langle \chi_W, \chi_V \rangle$.
:::

::: proof
Với một biểu diễn $U$ có các ma trận $\tau(g)$, đặt $p = \frac{1}{|G|}\sum_g \tau(g)$. Khi đó $\tau(h)p = p$ với mỗi $h$, nên $p$ biến $U$ vào $U^G$, và $p$ giữ nguyên mỗi vectơ của $U^G$. Vậy $p$ là một phép chiếu lên $U^G$, và $\dim U^G = \operatorname{tr}p = \frac{1}{|G|}\sum_g \chi_U(g)$, đó là công thức của Chương 2. Theo @thm:rgal-hom-invariants, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$. Theo @prop:chor-constructions, đặc trưng của $\operatorname{Hom}(V, W)$ là $\overline{\chi_V}\chi_W$. Vậy $\dim \operatorname{Hom}_G(V, W) = \frac{1}{|G|}\sum_g \chi_W(g)\overline{\chi_V(g)} = \langle \chi_W, \chi_V \rangle$. Đây là một số thực, nên nó bằng liên hợp phức của nó là $\langle \chi_V, \chi_W \rangle$.
:::

::: lean prop:chor-hom-dim
:::

Theo định lý Maschke (Chương 2), mỗi biểu diễn $V$ là tổng trực tiếp của các biểu diễn bất khả quy. Cho $W_1, \dots, W_k$ là các biểu diễn bất khả quy đôi một không tương đương, với các đặc trưng $\chi_1, \dots, \chi_k$, và giả sử $V \cong W_1^{a_1} \oplus \dots \oplus W_k^{a_k}$. Khi đó $\chi_V = a_1\chi_1 + \dots + a_k\chi_k$ theo @prop:chor-constructions.

::: corollary cor:chor-multiplicity (Bội từ đặc trưng) {lean="none: chứng minh cần việc phân tích một biểu diễn thành các biểu diễn bất khả quy và việc đặc trưng xác định biểu diễn, phần này được để lại cho một lượt sau"}
Trong phân tích này, $a_i = \langle \chi_V, \chi_i \rangle$. Vậy số các hạng tử tương đương với một biểu diễn bất khả quy $W$ là $\langle \chi_V, \chi_W \rangle$, trong mọi phân tích của $V$.
:::

::: proof
Theo @thm:chor-orthogonality, $\langle \chi_V, \chi_i \rangle = \sum_j a_j\langle \chi_j, \chi_i \rangle = a_i$. Một biểu diễn bất khả quy $W$ không tương đương với $W_i$ nào có $\langle \chi_V, \chi_W \rangle = 0$, và nó xuất hiện $0$ lần.
:::

Số này là bội của $W$ trong $V$, như trong A6, @prop:ssm-isotypic. Ở đây nó đến từ một tổng duy nhất trên $G$.

::: corollary cor:chor-determines (Đặc trưng xác định biểu diễn) {lean="none: chứng minh cần việc phân tích một biểu diễn thành các biểu diễn bất khả quy và việc đặc trưng xác định biểu diễn, phần này được để lại cho một lượt sau"}
Hai biểu diễn của $G$ có cùng đặc trưng thì tương đương.
:::

::: proof
Cho $V$ và $V'$ có cùng đặc trưng $\chi$. Theo @cor:chor-multiplicity, mỗi biểu diễn bất khả quy $W$ xuất hiện trong cả hai với bội $\langle \chi, \chi_W \rangle$. Vậy cả hai đều tương đương với cùng một tổng trực tiếp của các biểu diễn bất khả quy.
:::

Điều này trả lời câu hỏi của Mục 3.1. Hai biểu diễn của $S_3$ có cùng các vết thì tương đương, và ma trận $P$ tồn tại. Hệ quả này cần trường $\mathbb{C}$: trên một trường đặc số $p$, vết của $I_p$ bằng $0$, nên vết không thể nhìn thấy các bội.

::: theorem thm:chor-irreducibility (Phép thử tính bất khả quy)
Một biểu diễn $V \ne 0$ là bất khả quy đúng khi $\langle \chi_V, \chi_V \rangle = 1$.
:::

::: proof
Với phân tích ở trên, $\langle \chi_V, \chi_V \rangle = \sum_{i, j}a_ia_j\langle \chi_i, \chi_j \rangle = a_1^2 + \dots + a_k^2$. Các $a_i$ là số nguyên không âm, không phải tất cả đều bằng $0$. Tổng bằng $1$ đúng khi một $a_i$ bằng $1$ và các số còn lại bằng $0$, tức là khi $V$ bất khả quy.
:::

::: lean thm:chor-irreducibility
:::

Mặt phẳng của hình vuông có đặc trưng $2, -2, 0, 0, 0$ trên các lớp $1$, $r^2$, $\{r, r^3\}$, $\{s, sr^2\}$ và $\{sr, sr^3\}$ của $D_4$, với các cỡ $1, 1, 2, 2, 2$. Chuẩn của nó là $\frac{1}{8}(4 + 4) = 1$, nên nó bất khả quy. Đặc trưng chuẩn của $S_4$ có chuẩn $\frac{1}{24}(9 + 6 \cdot 1 + 3 \cdot 1 + 0 + 6 \cdot 1) = 1$, nên nó cũng bất khả quy. Nói chung, chuẩn bằng $2$ nghĩa là có hai hạng tử không tương đương, và chuẩn bằng $4$ nghĩa là có bốn hạng tử bất khả quy đôi một không tương đương, hoặc một hạng tử bất khả quy xuất hiện hai lần.

::: check chk:chor-orthogonality
1. Chứng minh rằng đặc trưng của $Q_8$ bậc $2$ có chuẩn $1$.
2. Một đặc trưng có chuẩn $3$. Bạn có thể nói gì về biểu diễn?
3. Biểu diễn nào của $S_3$ có đặc trưng $4, 0, -2$?
:::
