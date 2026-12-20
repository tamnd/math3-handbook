---
title: Định lý cấu trúc, dạng nhân tử bất biến
source: content/A4-rings/09-pid-modules/05-snf-invariant.md
source_hash: "7f0f0ad5"
translator: agent
reviewed_by: ""
---

Bây giờ ta ghép các mảnh lại. Một môđun hữu hạn sinh là một thương của $R^n$, và các cơ sở xếp chồng biến thương này thành một tổng trực tiếp của các môđun cyclic.

::: theorem thm:snf-structure (Môđun hữu hạn sinh trên một miền iđêan chính)
Cho $R$ là một miền iđêan chính và $M$ là một $R$-môđun hữu hạn sinh. Khi đó
$$ M \cong R^s \oplus R/(d_1) \oplus R/(d_2) \oplus \dots \oplus R/(d_t) $$
với một số nguyên $s \geq 0$ và các phần tử khác không, không khả nghịch $d_1, \dots, d_t$ của $R$, với $d_1 \mid d_2 \mid \dots \mid d_t$.
:::

::: proof
Cho $M$ được sinh ra bởi $n$ phần tử, và cho $\pi: R^n \to M$ gửi cơ sở chính tắc đến chúng. Nó là toàn ánh, nên $M \cong R^n / K$ với $K = \ker \pi$, theo định lý đẳng cấu thứ nhất. Theo @prop:snf-stacked, có các cơ sở xếp chồng $e_1, \dots, e_n$ và $d_1, \dots, d_r$ cho $K \subseteq R^n$. Theo @cor:snf-quotient-of-stacked,
$$ M \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} . $$
Nếu $d_i$ khả nghịch, thì $(d_i) = R$ và $R/(d_i) = 0$, nên ta bỏ các hạng tử này đi. Vì $d_1 \mid d_2 \mid \dots$, các phần tử khả nghịch đứng đầu: nếu $d_i$ khả nghịch và $j < i$, thì $d_j$ chia hết một phần tử khả nghịch, nên nó khả nghịch. Các phần tử còn lại khác không, không khả nghịch, và vẫn lần lượt chia hết cho nhau. Đặt $s = n - r$, và đánh số lại chúng là $d_1, \dots, d_t$.
:::

@thm:snf-structure là **định lý cấu trúc của môđun hữu hạn sinh** trên một miền iđêan chính. Chứng minh có tính kiến thiết khi ta tính toán được trong $R$: chọn các phần tử sinh, tìm một ma trận biểu diễn, và rút gọn nó về dạng chuẩn Smith. @sec:snf-uniqueness chứng minh rằng $s$ và các $d_i$, sai khác các phần tử khả nghịch, chỉ phụ thuộc vào $M$.

::: definition def:snf-invariant-factors (Nhân tử bất biến của một môđun)
Trong @thm:snf-structure, các phần tử $d_1, \dots, d_t$, mỗi phần tử sai khác một phần tử khả nghịch, là **các nhân tử bất biến của môđun** $M$, và số nguyên $s$ là *hạng* của $M$.
:::

::: lean def:snf-invariant-factors
:::

Trên $\mathbb{Z}$ ta lấy các $d_i$ dương, và đây là các nhân tử bất biến của một nhóm abel trong A3 (@def:fab-invariant-factors). Trên $F[x]$ ta lấy chúng monic. Với môđun $V_A$ của một ma trận, chúng là các nhân tử bất biến khác $1$ của A2 (@def:rcf-invariant-factors), như Chương 10 chỉ ra. Nếu $M$ tự do, hạng của $M$ trùng với hạng của một môđun tự do (@def:modh-rank), vì khi đó $t = 0$ theo @thm:snf-uniqueness.

::: example ex:snf-structure (Môđun ở dạng nhân tử bất biến)
1. $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ được biểu diễn bởi $\operatorname{diag}(4, 6)$. Các định thức con của nó cho $\Delta_1 = 2$ và $\Delta_2 = 24$, nên dạng chuẩn Smith là $\operatorname{diag}(2, 12)$, và $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/12$. Các nhân tử bất biến là $2, 12$, và hạng là $0$.
2. Ma trận $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{pmatrix}$ có $\Delta_1 = 1$, $\Delta_2 = 3$ và định thức $0$. Vậy dạng chuẩn Smith của nó là $\operatorname{diag}(1, 3, 0)$, và nhóm mà nó biểu diễn là $\mathbb{Z} \oplus \mathbb{Z}/3$, có hạng $1$ với một nhân tử bất biến duy nhất $3$.
3. Với $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$, môđun $V_A$ trên $\mathbb{Q}[x]$ là $\mathbb{Q}[x]/((x - 2)^2)$, theo @ex:snf-two-reductions. Nó có hạng $0$ và một nhân tử bất biến duy nhất $(x - 2)^2$.
4. $R^n$ có hạng $n$ và không có nhân tử bất biến nào. Môđun không có hạng $0$ và không có nhân tử bất biến nào.
:::

Ví dụ tiếp theo vẽ ra phép đẳng cấu.

::: example ex:snf-lattice-quotient (Một thương của lưới mặt phẳng)
Cho $N \subseteq \mathbb{Z}^2$ được sinh ra bởi $(2, 4)$ và $(6, 2)$, các cột của $A = \begin{pmatrix} 2 & 6 \\ 4 & 2 \end{pmatrix}$. @alg:snf-smith cho $\operatorname{diag}(2, 10)$, với
$$ P = \begin{pmatrix} 1 & 0 \\ 2 & -1 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & -3 \\ 0 & 1 \end{pmatrix}, \qquad PAQ = \begin{pmatrix} 2 & 0 \\ 0 & 10 \end{pmatrix} . $$
Ánh xạ $v \mapsto Pv$ gửi $N$ lên $2\mathbb{Z} \oplus 10\mathbb{Z}$. Vậy
$$ (a, b) \mapsto (a \bmod 2, \ (2a - b) \bmod 10) $$
là một đẳng cấu $\mathbb{Z}^2 / N \to \mathbb{Z}/2 \oplus \mathbb{Z}/10$. Nhóm có $20 = |\det A|$ phần tử. Lớp của $(1, 2)$ có cấp $2$, và lớp của $(0, 1)$ có cấp $10$. @fig:snf-lattice-quotient ghi cho mỗi điểm của một hình bình hành của $N$ ảnh của nó.
:::

::: figure fig:snf-lattice-quotient {fig=a4-snf-lattice-quotient width=0.85}
Thương $\mathbb{Z}^2 / N$ với $N$ sinh bởi $(2, 4)$ và $(6, 2)$. Các điểm được khoanh tròn là các điểm của $N$. Hai mươi điểm của $\mathbb{Z}^2$ trong hình bình hành tô màu, tính cả hai cạnh của nó, nằm trong hai mươi lớp khác nhau. Mỗi điểm mang cặp $(a \bmod 2, (2a - b) \bmod 10)$ của lớp của nó trong $\mathbb{Z}/2 \oplus \mathbb{Z}/10$.
:::

Với một môđun có hạng $0$, nhân tử bất biến cuối cùng có một ý nghĩa riêng.

::: proposition prop:snf-annihilator (Nhân tử bất biến cuối cùng)
Cho $M$ là một $R$-môđun hữu hạn sinh có hạng $0$, với các nhân tử bất biến $d_1 \mid \dots \mid d_t$. Khi đó $\operatorname{Ann}(M) = (d_t)$, và có một phần tử của $M$ có linh hóa tử $(d_t)$.
:::

::: proof
Viết $M = R/(d_1) \oplus \dots \oplus R/(d_t)$. Vì $d_i \mid d_t$, $d_t$ triệt tiêu mỗi hạng tử, nên $(d_t) \subseteq \operatorname{Ann}(M)$. Phần tử $m = (0, \dots, 0, 1)$ có $\operatorname{Ann}(m) = (d_t)$, nên $\operatorname{Ann}(M) \subseteq \operatorname{Ann}(m) = (d_t)$.
:::

Với $R = \mathbb{Z}$, điều này nói rằng một nhóm abel hữu hạn có một phần tử mà cấp của nó là số mũ của nhóm, như trong @prop:fab-exponent-element của A3. Với $V_A$, nó nói rằng nhân tử bất biến cuối cùng là đa thức tối tiểu của $A$.

::: check chk:snf-invariant
1. Tìm các nhân tử bất biến của $\mathbb{Z}/6 \oplus \mathbb{Z}/10 \oplus \mathbb{Z}/15$.
2. $\mathbb{Q}[x]$-môđun $M$ được biểu diễn bởi $\operatorname{diag}(x, x(x - 1))$. Tìm các nhân tử bất biến của nó và $\operatorname{Ann}(M)$.
3. Tìm linh hóa tử của $\mathbb{Z}/4 \oplus \mathbb{Z}/6$, và một phần tử của nó có linh hóa tử là cùng iđêan đó.
:::
