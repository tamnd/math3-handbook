---
title: "Định lý giao Krull"
source: content/A7-commutative-algebra/08-completion-artin-rees/07-acmp-krull-intersection.md
source_hash: "6399a7cd"
translator: agent
reviewed_by: ""
---

Ánh xạ $M \to \hat{M}$ có hạt nhân $\bigcap_n I^nM$, tức các phần tử gần $0$ đến mọi cấp. Với các vành Noether, bổ đề Artin-Rees tìm ra hạt nhân này.

::: theorem thm:acmp-krull-intersection (Định lý giao Krull)
Cho $A$ là một vành Noether, $I$ là một iđêan, $M$ là một $A$-môđun hữu hạn sinh, và $N = \bigcap_{n \ge 0} I^nM$.

1. $IN = N$. Có một $r \in I$ với $(1 - r)N = 0$, và
$$ N = \{ x \in M : (1 - a)x = 0 \text{ với một } a \in I \} . $$
2. Nếu $I$ nằm trong căn Jacobson của $A$, thì $N = 0$. Đặc biệt, điều này đúng khi $A$ là vành địa phương và $I \neq A$.
3. Nếu $A$ là một miền nguyên và $I \neq A$, thì $\bigcap_{n \ge 0} I^n = 0$.
:::

::: proof
1. Lấy $c$ như trong @thm:acmp-artin-rees cho $N \subseteq M$. Vì $N \subseteq I^{c+1}M$, ta có
$$ N = N \cap I^{c+1}M = I(N \cap I^cM) = IN . $$
Môđun $N$ hữu hạn sinh, theo A4, @prop:noeth-fg-module. Áp dụng mẹo định thức (@lem:intx-determinant-trick) cho ánh xạ đồng nhất của $N$. Ta được $a_1, \dots, a_m \in I$ với $(1 + a_1 + \dots + a_m)N = 0$, nên $r = -(a_1 + \dots + a_m)$ thỏa mãn $(1 - r)N = 0$. Điều này chứng minh một chiều bao hàm của khẳng định cuối. Với chiều còn lại, cho $x = ax$ với $a \in I$. Khi đó $x = a^nx \in I^nM$ với mọi $n$.
2. Ta có $IN = N$, và $I$ nằm trong căn Jacobson. Vậy $N = 0$ theo bổ đề Nakayama (A6, @thm:jrad-nakayama). Trong một vành địa phương, căn Jacobson là iđêan tối đại, iđêan này chứa mọi $I \neq A$.
3. Lấy $M = A$. Trong phần 1, $1 - r \neq 0$ vì $1 \notin I$. Trong một miền nguyên, $(1 - r)N = 0$ khi đó cho $N = 0$.
:::

::: lean thm:acmp-krull-intersection
:::

Phần 2 là phát biểu thường được gọi là **định lý giao Krull**. Phần 3 có cùng chứng minh cho một môđun $M$ trên một miền nguyên mà trong đó $ax = 0$ kéo theo $a = 0$ hoặc $x = 0$. Cần có một điều kiện nào đó trên $I$. Trong $\mathbb{Z}/6$ với $I = (3)$, giao là $N = (3)$, và $r = 3$ thỏa mãn $(1 - 3) \cdot 3 = -6 = 0$. Đầy đủ hóa của $\mathbb{Z}/6$ theo $(3)$ là $\mathbb{Z}/3$, nên nó quên mất $N$.

::: corollary cor:acmp-embeds (Một vành địa phương Noether nhúng vào đầy đủ hóa của nó)
Cho $A$ là một vành địa phương Noether với iđêan tối đại $\mathfrak{m}$, và ký hiệu $\hat{\ }$ là đầy đủ hóa $\mathfrak{m}$-adic.

1. Với một $A$-môđun hữu hạn sinh $M$, ánh xạ $M \to \hat{M}$ là đơn ánh. Đặc biệt, $A \to \hat{A}$ là đơn ánh.
2. Mọi môđun con $N$ của $M$ đều đóng trong tôpô $\mathfrak{m}$-adic: $N = \bigcap_{n \ge 0} (N + \mathfrak{m}^nM)$.
3. Với mọi iđêan $J$ của $A$, $J\hat{A} \cap A = J$.
:::

::: proof
Phần 1 là phần 2 của định lý, vì hạt nhân là $\bigcap \mathfrak{m}^nM$. Với phần 2, áp dụng định lý cho $M/N$, môđun có môđun con $\mathfrak{m}^n(M/N)$ bằng $(N + \mathfrak{m}^nM)/N$. Với phần 3, cho $a \in J\hat{A} \cap A$. Ánh xạ $\hat{A} \to A/\mathfrak{m}^n$ gửi $J\hat{A}$ vào $(J + \mathfrak{m}^n)/\mathfrak{m}^n$. Vậy $a \in J + \mathfrak{m}^n$ với mọi $n$, và $a \in J$ theo phần 2.
:::

::: lean cor:acmp-embeds
:::

Nhờ phần 3, ta có thể quyết định trong $\hat{A}$ xem một phần tử của $A$ có nằm trong một iđêan hay không, và ở đó có thể tính toán với chuỗi lũy thừa.

## Khi định lý không đúng

::: example ex:acmp-roots-of-x (Một miền địa phương với $\mathfrak{m}^2 = \mathfrak{m}$)
Gọi $B$ là vành các đa thức trên $k$ theo $x, x^{1/2}, x^{1/4}, x^{1/8}, \dots$. Nó là hợp của các vành đa thức $k[x^{1/2^j}]$, nên nó là một miền nguyên. Gọi $\mathfrak{n}$ là iđêan các phần tử có hạng tử tự do bằng $0$, một iđêan tối đại, và đặt $A = B_{\mathfrak{n}}$. Mỗi phần tử sinh $x^{1/2^j}$ là bình phương của $x^{1/2^{j+1}}$, nên $\mathfrak{n}^2 = \mathfrak{n}$, và iđêan tối đại $\mathfrak{m} = \mathfrak{n}A$ của $A$ thỏa mãn $\mathfrak{m}^2 = \mathfrak{m}$. Vậy $\bigcap \mathfrak{m}^n = \mathfrak{m} \neq 0$ trong một miền địa phương, và $\hat{A} = A/\mathfrak{m} = k$. Theo định lý, $A$ không là Noether. Dãy $(x) \subsetneq (x^{1/2}) \subsetneq (x^{1/4}) \subsetneq \cdots$ cho thấy điều này một cách trực tiếp. Bổ đề Artin-Rees cũng không đúng. Với $N = (x)$, ta có $N \cap \mathfrak{m}^n = N$ với mọi $n$. Một bộ lọc ổn định sẽ cho $\mathfrak{m}N = N$, nên $x = bx$ với $b \in \mathfrak{m}$, điều không thể xảy ra trong một miền nguyên.
:::

@fig:acmp-krull so sánh vành này với $\mathbb{Z}$.

::: figure fig:acmp-krull {fig=a7-acmp-krull width=0.85}
Bên trái: các lũy thừa của $(2)$ trong $\mathbb{Z}$, vẽ thành các thanh ngắn dần mà chỉ có $0$ nằm trong tất cả. Bên phải: các lũy thừa của $\mathfrak{m}$ trong vành của @ex:acmp-roots-of-x. Mọi thanh đều bằng nhau, và $x$ nằm trong mọi lũy thừa.
:::

Kết luận này đúng với một số vành không Noether và sai với một số vành khác. Trong vành các mầm tại $0$ của các hàm thực trơn trên đường thẳng, iđêan tối đại là $(x)$, một iđêan chính. Hàm $e^{-1/x^2}$, với giá trị $0$ tại $0$, có mọi đạo hàm bằng $0$ tại $0$. Vậy nó nằm trong $(x^n)$ với mọi $n$, và giao khác không. Chuỗi Taylor của nó là $0$, và ánh xạ vào đầy đủ hóa làm mất nó.

::: pitfall
Phần 3 của định lý không cần vành địa phương, nhưng phần 2 thì thực sự cần căn Jacobson. Với $\mathbb{Z}$-môđun $M = \mathbb{Z}/3$ và $I = (2)$, ta có $I^nM = M$ với mọi $n$, mặc dù $\mathbb{Z}$ là một miền nguyên Noether và $I \neq \mathbb{Z}$. Ở đây $(1 - r)M = 0$ với $r = 4$.
:::

::: check chk:acmp-krull-intersection
1. Tìm $\bigcap_n I^n$ và một $r$ như trong phần 1 với $A = \mathbb{Z}/12$ và $I = (2)$.
2. Cho $A = k[x]$ và $I = (x)$. Tìm $\bigcap_n I^nM$ với $M = k[x]/(x^3(x - 1))$.
3. Cho $A$ là một vành địa phương Noether và $J_1, J_2$ là các iđêan với $J_1\hat{A} = J_2\hat{A}$. Chứng minh rằng $J_1 = J_2$.
:::
