---
title: "Bộ lọc và tôpô adic"
source: content/A7-commutative-algebra/08-completion-artin-rees/02-acmp-topology.md
source_hash: "402fe9b4"
translator: agent
reviewed_by: ""
---

Trong suốt chương này, $A$ là một vành giao hoán có đơn vị $1$, $I$ là một iđêan của $A$, và $M$ là một $A$-môđun. Ta viết $I^0 = A$. Các môđun con $I^nM$ nhỏ dần khi $n$ tăng. Ta gọi hai phần tử là gần nhau khi hiệu của chúng nằm trong $I^nM$ với một $n$ lớn.

::: definition def:acmp-filtration (Bộ lọc)
Một bộ lọc của một $A$-môđun $M$ là một xích $M = M_0 \supseteq M_1 \supseteq M_2 \supseteq \cdots$ các môđun con. Nó là một bộ lọc theo $I$ khi $I M_n \subseteq M_{n+1}$ với mọi $n \ge 0$.
:::

::: lean def:acmp-filtration
:::

Các lũy thừa của $I$ cho bộ lọc $M_n = I^nM$. Một môđun con $N \subseteq M$ có hai bộ lọc loại này: bộ lọc bởi các lũy thừa của chính nó $I^nN$, và bộ lọc cảm sinh $N \cap I^nM$. Cả hai đều là bộ lọc theo $I$, và $I^nN \subseteq N \cap I^nM$. Hai bộ lọc này có thể cách nhau bao xa là chủ đề của @sec:acmp-artin-rees.

## Tôpô sinh bởi một bộ lọc

Cho $(M_n)$ là một bộ lọc của $M$. Một tập con $U \subseteq M$ được gọi là mở khi với mỗi $x \in U$ có một $n$ sao cho $x + M_n \subseteq U$. Điều này xác định một tôpô trên $M$. Mỗi lớp kề $x + M_n$ là mở, vì $y \in x + M_n$ kéo theo $y + M_n = x + M_n$. Phần bù của nó là một hợp các lớp kề của $M_n$, nên lớp kề này cũng đóng. Phép cộng liên tục, vì $(x + M_n) + (y + M_n) \subseteq x + y + M_n$.

::: definition def:acmp-adic-topology (Tôpô $I$-adic)
**Tôpô $I$-adic** trên một $A$-môđun $M$ là tôpô cho bởi bộ lọc $M_n = I^nM$. Với $M = A$, đó là tôpô $I$-adic của vành $A$.
:::

::: lean def:acmp-adic-topology
:::

Trong $A$, phép nhân cũng liên tục: $(x + I^n)(y + I^n) \subseteq xy + I^n$. Ánh xạ $A \times M \to M$ liên tục vì cùng lý do đó. @fig:acmp-filtration vẽ các lân cận $I^nM$ của $0$.

::: figure fig:acmp-filtration {fig=a7-acmp-filtration width=0.6}
Các môđun con $M \supseteq IM \supseteq I^2M \supseteq I^3M$ vẽ thành các đĩa co dần quanh $0$. Các điểm là số nguyên, với $M = \mathbb{Z}$ và $I = (5)$. Số $125$ gần $0$ hơn $25$, và $25$ gần hơn $5$.
:::

Với $A = \mathbb{Z}$ và $I = (10)$, các số $9, 99, 999, \dots$ hội tụ về $-1$, vì $10^n - 1 - (-1) = 10^n \in I^n$. Trong $k[x]$ với $I = (x)$, các tổng $1 + x + \dots + x^{n-1}$ thỏa mãn $(1 - x)(1 + x + \dots + x^{n-1}) = 1 - x^n$. Vậy chúng tiến gần đến một nghịch đảo của $1 - x$, mà $k[x]$ không chứa. Mục tiếp theo thêm vào các giới hạn còn thiếu.

Một giới hạn chỉ duy nhất khi không có phần tử khác không nào gần $0$ đến mọi cấp. Đặt $K = \bigcap_{n} M_n$. Nếu $x$ và $y$ khác nhau và $x - y \notin K$, thì $x - y \notin M_n$ với một $n$ nào đó, và các tập mở $x + M_n$ và $y + M_n$ rời nhau. Nếu $x - y \in K$, thì mọi tập mở chứa $x$ đều chứa $y$. Vậy tôpô là Hausdorff đúng khi
$$ \bigcap_{n \ge 0} M_n = 0 . $$ {#eq:acmp-hausdorff}
Với tôpô $I$-adic, đây là điều kiện $\bigcap_n I^nM = 0$, và @sec:acmp-krull-intersection cho biết khi nào nó đúng. Điều kiện này sai trong $\mathbb{Z}/6$ với $I = (3)$, ở đó $I^n = I$ với mọi $n \ge 1$. Nó cũng sai khi $I = A \ne 0$, ở đó các tập mở duy nhất là $\emptyset$ và $A$.

## Bộ lọc ổn định

::: definition def:acmp-stable (Bộ lọc $I$-ổn định)
Một **bộ lọc $I$-ổn định** của $M$ là một bộ lọc $(M_n)$ theo $I$ sao cho có một $c \ge 0$ để $I M_n = M_{n+1}$ với mọi $n \ge c$.
:::

::: lean def:acmp-stable
:::

Khi đó $M_{n+c} = I^nM_c$ với mọi $n \ge 0$. Bộ lọc $(I^nM)$ ổn định với $c = 0$. Trong $\mathbb{Z}$ với $I = (2)$, xích $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}, (2), (4), (8), \dots$ ổn định với $c = 2$. Xích hằng $M_n = \mathbb{Z}$ là một bộ lọc theo $I$ không ổn định, và tôpô của nó chỉ có hai tập mở.

::: proposition prop:acmp-same-topology (Các bộ lọc ổn định cho cùng một tôpô)
Cho $(M_n)$ và $(M'_n)$ là hai bộ lọc $I$-ổn định của một $A$-môđun $M$. Khi đó có một $c \ge 0$ sao cho
$$ M_{n+c} \subseteq M'_n \qquad \text{và} \qquad M'_{n+c} \subseteq M_n \qquad \text{với mọi } n \ge 0 . $$ {#eq:acmp-bounded}
Vậy cả hai bộ lọc đều xác định tôpô $I$-adic của $M$.
:::

::: proof
Chọn $c$ sao cho $I M_n = M_{n+1}$ và $I M'_n = M'_{n+1}$ với mọi $n \ge c$. Vì $I M'_n \subseteq M'_{n+1}$ với mọi $n$ và $M'_0 = M$, quy nạp cho $I^nM \subseteq M'_n$. Vậy $M_{n+c} = I^nM_c \subseteq I^nM \subseteq M'_n$. Bao hàm thức kia đúng do tính đối xứng. Theo @eq:acmp-bounded, mỗi $M'_n$ chứa một $M_m$ nào đó và ngược lại, nên các tập mở là như nhau. Một trong hai bộ lọc có thể là $(I^nM)$.
:::

::: lean prop:acmp-same-topology
:::

Các bộ lọc này khác nhau bởi một độ dịch chỉ số bị chặn, và điều này mạnh hơn việc hai tôpô bằng nhau. Trong $\mathbb{Z}$ với $I = (2)$, xích $M_n = (4^n)$ cho tôpô $I$-adic, nhưng không có $c$ nào thỏa mãn $(2^{n+c}) \subseteq (4^n)$ với mọi $n$.

::: check chk:acmp-topology
1. Trong $\mathbb{Z}$ với $I = (3)$, số nào trong các số $27$, $30$ và $80$ gần $-1$ nhất?
2. Chứng tỏ rằng $(M_n)$ với $M_n = (4^n)$ trong $\mathbb{Z}$ không phải một bộ lọc theo $(2)$.
3. Cho $I^2 = 0$. Mô tả các tập mở của tôpô $I$-adic của $A$.
:::
