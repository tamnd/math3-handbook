---
title: "Ba con số"
source: content/A7-commutative-algebra/09-hilbert-samuel/05-hsam-three.md
source_hash: "1add63f8"
translator: agent
reviewed_by: ""
---

Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether. Bây giờ có ba con số đo kích thước của nó.

1. Số $\dim A$, cận trên đúng của độ dài các xích iđêan nguyên tố trong $A$ (@def:prsp-krull-dimension).
2. Số $d(A)$, bậc của đa thức Hilbert-Samuel, tính được bằng một iđêan định nghĩa bất kỳ (@prop:hsam-independent).
3. Số $\delta(A)$, số phần tử ít nhất sinh ra một iđêan định nghĩa của $A$.

Số thứ nhất cần các xích, số thứ hai cần một phép đếm, và số thứ ba cần các phương trình. Số cuối cùng là hữu hạn, vì $\mathfrak{m}$ hữu hạn sinh. Nó bằng $0$ đúng khi ta có thể lấy iđêan không làm một iđêan định nghĩa, tức là khi $A$ là vành Artin. Đường cong nút có $d(A) = 1$ theo @eq:hsam-curve-length, và định lý chiều sẽ cho $\dim A = 1$. Nó có $\delta(A) = 1$, vì $x$ sinh ra một iđêan định nghĩa: modulo $x$, phương trình trở thành $y^2 = 0$.

Ta sẽ đi vòng quanh tam giác $\delta \ge d \ge \dim \ge \delta$ của @fig:hsam-three. Mục này chứng minh hai bất đẳng thức đầu tiên.

::: figure fig:hsam-three {fig=a7-hsam-three width=0.6}
Ba con số của một vành địa phương Noether. Mỗi mũi tên đi từ số lớn hơn tới số nhỏ hơn, kèm theo nơi chứng minh nó.
:::

::: proposition prop:hsam-d-le-delta (Sự tăng trưởng không vượt quá số phương trình)
Với một vành địa phương Noether $A$, ta có $d(A) \le \delta(A)$.
:::

::: proof
Cho $\mathfrak{q}$ là một iđêan định nghĩa với $r = \delta(A)$ phần tử sinh. Theo @thm:hsam-samuel, bậc của $\chi_{\mathfrak{q}, A}$ nhiều nhất là $r$, và bậc này là $d(A)$.
:::

::: lean prop:hsam-d-le-delta
:::

## Sự tăng trưởng trong các dãy khớp

Với bất đẳng thức thứ hai, mỗi lần ta chia cho một phần tử, và ta phải thấy rằng sự tăng trưởng giảm xuống. Cho $N \subseteq M$ là các môđun hữu hạn sinh và $\mathfrak{q}$ là một iđêan định nghĩa. Hạt nhân của $M/\mathfrak{q}^nM \to (M/N)/\mathfrak{q}^n(M/N)$ là $N/(N \cap \mathfrak{q}^nM)$, chứ không phải $N/\mathfrak{q}^nN$. Bổ đề Artin-Rees (@thm:acmp-artin-rees) nói rằng hai bộ lọc của $N$ gần nhau. Có một số nguyên $c \ge 0$ sao cho
$$ N \cap \mathfrak{q}^nM = \mathfrak{q}^{n - c}(N \cap \mathfrak{q}^cM) \qquad \text{với mọi } n \ge c . $$ {#eq:hsam-artin-rees}

::: lemma lem:hsam-additive (Các hạng tử cao nhất cộng lại)
Cho $0 \to N \to M \to L \to 0$ là một dãy khớp các $A$-môđun hữu hạn sinh với $N \ne 0$, và cho $\mathfrak{q}$ là một iđêan định nghĩa của $A$. Khi đó
$$ \chi_{\mathfrak{q}, M} = \chi_{\mathfrak{q}, L} + \chi_{\mathfrak{q}, N} - \rho , $$
trong đó $\rho$ là một đa thức với $\deg \rho < d(N)$. Đặc biệt, $d(M) = \max(d(N), d(L))$.
:::

::: proof
Ta có thể lấy $N \subseteq M$ và $L = M/N$. Đặt $\lambda(n) = \ell(N/(N \cap \mathfrak{q}^nM))$. Theo tính cộng tính, $\lambda(n) = \ell(M/\mathfrak{q}^nM) - \ell(L/\mathfrak{q}^nL)$, nên $\lambda$ là một đa thức với $n$ đủ lớn. Theo @eq:hsam-artin-rees, với $n \ge c$
$$ \mathfrak{q}^nN \subseteq N \cap \mathfrak{q}^nM \subseteq \mathfrak{q}^{n - c}N , \qquad \text{nên} \qquad \chi_{\mathfrak{q}, N}(n - c) \le \lambda(n) \le \chi_{\mathfrak{q}, N}(n) $$
với $n$ đủ lớn. Hai đa thức ở ngoài có cùng bậc và cùng hệ số cao nhất. Vậy $\lambda$ cũng có bậc và hệ số cao nhất đó, và $\rho = \chi_{\mathfrak{q}, N} - \lambda$ có bậc nhỏ hơn $d(N)$. Từ đó suy ra khẳng định cuối, vì mọi hệ số cao nhất đều dương và không thể triệt tiêu nhau.
:::

::: lean lem:hsam-additive
:::

::: corollary cor:hsam-drop (Chia cho một phần tử không là ước của không)
Cho $M \ne 0$ là một $A$-môđun hữu hạn sinh, và cho $x \in \mathfrak{m}$ sao cho $xu = 0$ với $u \in M$ kéo theo $u = 0$. Khi đó $d(M/xM) \le d(M) - 1$.
:::

::: proof
Phép nhân với $x$ là một đẳng cấu từ $M$ lên $N = xM$, nên $\chi_{\mathfrak{q}, N} = \chi_{\mathfrak{q}, M}$. Trong @lem:hsam-additive với $L = M/xM$, hai hạng tử này triệt tiêu nhau, và $\chi_{\mathfrak{q}, L} = \rho$ có bậc nhỏ hơn $d(M)$.
:::

::: lean cor:hsam-drop
:::

## Các xích bị chặn bởi sự tăng trưởng

Cho $C \ne 0$ là một vành thương của $A$. Số $d(C)$ có thể tính trên $C$ hoặc trên $A$, vì các lũy thừa của hai iđêan tối đại tác động lên $C$ theo cùng một cách.

::: proposition prop:hsam-dim-le-d (Số chiều không vượt quá sự tăng trưởng)
Với một vành địa phương Noether $A$, ta có $\dim A \le d(A)$. Đặc biệt, $\dim A$ hữu hạn.
:::

::: proof
Ta dùng quy nạp theo $d(A) \ge 0$. Nếu $d(A) = 0$, thì $\ell(A/\mathfrak{m}^n)$ là hằng với $n$ đủ lớn, nên $\mathfrak{m}^n = \mathfrak{m}^{n + 1}$ với một $n$ nào đó. Theo bổ đề Nakayama, $\mathfrak{m}^n = 0$. Khi đó $\mathfrak{m}$ là iđêan nguyên tố duy nhất của $A$, và $\dim A = 0$.

Cho $d(A) \ge 1$, và cho $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_l$ là một xích các iđêan nguyên tố. Ta phải chỉ ra rằng $l \le d(A)$, và ta có thể giả sử $l \ge 1$. Miền nguyên $B = A/\mathfrak{p}_0$ là một vành địa phương Noether. Iđêan tối đại của $B$ là ảnh của $\mathfrak{m}$, nên $B/\mathfrak{m}^nB$ là một thương của $A/\mathfrak{m}^n$. Do đó $d(B) \le d(A)$.

Chọn $x \in \mathfrak{p}_1$ nằm ngoài $\mathfrak{p}_0$. Ảnh của nó trong miền nguyên $B$ khác không, nên đó là một phần tử không là ước của không, và nó không khả nghịch. Đặt $C = B/xB$, một vành địa phương Noether khác không. Theo @cor:hsam-drop, $d(C) \le d(B) - 1 \le d(A) - 1$. Theo giả thiết quy nạp, $\dim C \le d(C)$. Các iđêan nguyên tố $\mathfrak{p}_1, \dots, \mathfrak{p}_l$ đều chứa $\mathfrak{p}_0$ và $x$, nên chúng cho một xích có độ dài $l - 1$ trong $C$. Vậy $l - 1 \le \dim C \le d(A) - 1$.
:::

::: lean prop:hsam-dim-le-d
:::

::: check chk:hsam-three
1. Tìm $\dim A$, $d(A)$ và $\delta(A)$ với $A = k[x, y]_{(x, y)}$ và với $A = k[x]/(x^3)$.
2. Cho $A = \mathbb{Z}_{(p)}$ và $M = \mathbb{Z}_{(p)} \oplus \mathbb{Z}/p$. Tìm $\ell(M/p^nM)$, rồi đọc ra $d(M)$.
3. Trong @lem:hsam-additive, lấy $A = M = k[x]_{(x)}$, $N = xM$ và $\mathfrak{q} = (x)$. Tính $\rho$, và số $c$ nhỏ nhất trong @eq:hsam-artin-rees.
:::
