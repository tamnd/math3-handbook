---
title: "Biến phân"
source: content/C8-classical-mechanics/03-variational-principles/02-varp-first-variation.md
source_hash: "12aca439"
translator: agent
reviewed_by: ""
---

Một hàm trên $\mathbb{R}^n$ có đạo hàm theo các hướng. Một phiếm hàm có đối số là một đường cong, và khi đó một hướng là một trường vectơ dọc theo đường cong. Mục này tính đạo hàm ấy [@arnold1989, §12], [@gelfandfomin1963, Chapter 1].

## Phiếm hàm

::: definition def:varp-functional (Phiếm hàm của một Lagrangian)
Cho $W \subseteq \mathbb{R}^n \times \mathbb{R}^n \times \mathbb{R}$ là một tập mở. Cho $L(q, v, t)$ là một hàm liên tục trên $W$ với các đạo hàm riêng $L_{q^i}$ và $L_{v^i}$ liên tục. Với một đường cong $C^1$ $q \colon [a, b] \to \mathbb{R}^n$ có $(q(t), q'(t), t) \in W$ với mọi $t$, đặt
$$ S(q) = \int_a^b L(q(t), q'(t), t) \, dt . $$ {#eq:varp-functional}
Ta gọi $S$ là [phiếm hàm]{.idx} của Lagrangian $L$, và ta gọi các đường cong này là chấp nhận được.
:::

::: lean def:varp-functional
:::

Ta viết $L_q = (L_{q^1}, \dots, L_{q^n})$ và $L_v = (L_{v^1}, \dots, L_{v^n})$, và $L_q \cdot h = \sum_i L_{q^i} h^i$. Như trong Chương 2, $q$ và $v$ là các biến độc lập của $L$. Ta lấy các đạo hàm riêng trước, rồi sau đó mới đặt $v = q'(t)$.

Tập $W$ là quan trọng. Với độ dài của một đường cong trong mặt phẳng, $L = \lvert v \rvert$. Hàm này không khả vi tại $v = 0$, nên $W$ là tập $v \ne 0$, và các đường cong chấp nhận được là các đường cong chính quy. Với thời gian đi xuống, $W$ còn cần $y > 0$, nên điểm xuất phát của hạt cườm nằm ngoài nó. Ta phải xét riêng điểm đó.

::: definition def:varp-variation (Biến phân với hai đầu cố định)
Cho $q \colon [a, b] \to \mathbb{R}^n$ là một đường cong $C^1$. Một biến phân của $q$ là một họ các đường cong $q_s$, với $\lvert s \rvert < \varepsilon$, có $q_0 = q$, mà $Q(s, t) = q_s(t)$ có các đạo hàm riêng $\partial_s Q$, $\partial_t Q$ và $\partial_s\partial_t Q$ liên tục. Trường biến phân của nó là $h(t) = \partial_s Q(0, t)$. Nó là một **biến phân với hai đầu cố định** nếu $q_s(a) = q(a)$ và $q_s(b) = q(b)$ với mọi $s$. Khi đó $h(a) = h(b) = 0$.
:::

::: lean def:varp-variation
:::

Trong @fig:varp-variation các đường cong của một biến phân có chung cả hai đầu.

::: figure fig:varp-variation {fig=c8-varp-variation width=0.75}
Một đường cong $q$ (đậm) và một biến phân $q_s$ với hai đầu cố định. Các mũi tên là trường biến phân $h$, triệt tiêu tại hai đầu.
:::

Với mỗi trường $C^1$ $h$ có $h(a) = h(b) = 0$, họ $q_s = q + sh$ là một biến phân như vậy, với trường biến phân $h$. Với một họ tổng quát, @lem:li-differentiate-under cho
$$ \partial_s Q(s, t) = \partial_s Q(s, a) + \int_a^t \partial_s\partial_\tau Q(s, \tau) \, d\tau , $$ {#eq:varp-mixed}
nên $h$ là $C^1$ và $h'(t) = \partial_s\partial_t Q(0, t)$.

## Biến phân thứ nhất

::: theorem thm:varp-first-variation (Biến phân thứ nhất)
Cho $q_s$ là một biến phân của một đường cong chấp nhận được $q$ với trường biến phân $h$, không nhất thiết có hai đầu cố định. Với $\lvert s \rvert$ nhỏ, các đường cong $q_s$ là chấp nhận được, $S(q_s)$ khả vi tại $s = 0$, và đạo hàm của nó tại đó là
$$ \delta S(q)[h] = \int_a^b \big( L_q \cdot h + L_v \cdot h' \big) \, dt , $$ {#eq:varp-first-variation}
với $L_q$ và $L_v$ lấy tại $(q(t), q'(t), t)$. Nếu $t \mapsto L_v(q(t), q'(t), t)$ là $C^1$, thì
$$ \delta S(q)[h] = \int_a^b \Big( L_q - \frac{d}{dt} L_v \Big) \cdot h \, dt + \big[ L_v \cdot h \big]_a^b . $$ {#eq:varp-first-variation-parts}
:::

::: proof
Tập các điểm $(q(t), q'(t), t)$, $a \le t \le b$, là compact trong tập mở $W$. Vì $Q$ và $\partial_t Q$ liên tục, và liên tục đều trên $[-\varepsilon/2, \varepsilon/2] \times [a, b]$, có một $\varepsilon_1 > 0$ sao cho $(q_s(t), q_s'(t), t) \in W$ với $\lvert s \rvert < \varepsilon_1$. Ở đó hàm $\varphi(s, t) = L(q_s(t), q_s'(t), t)$ liên tục. Theo quy tắc dây chuyền, nó có đạo hàm riêng liên tục
$$ \partial_s \varphi = L_q \cdot \partial_s Q + L_v \cdot \partial_s\partial_t Q . $$
Đặt $t = a + (b - a)\tau$ và dùng @lem:li-differentiate-under trên $0 \le \tau \le 1$. Vậy $S(q_s)$ khả vi, với đạo hàm $\int_a^b \partial_s\varphi \, dt$. Tại $s = 0$ ta có $\partial_s Q = h$ và $\partial_s\partial_t Q = h'$, đó là @eq:varp-first-variation. Khi $L_v$ là $C^1$ dọc theo $q$, lấy tích phân từng phần (@thm:integration-by-parts) với $L_v \cdot h'$.
:::

::: lean thm:varp-first-variation
:::

Đạo hàm này chỉ phụ thuộc vào họ thông qua $h$. Nó tuyến tính theo $h$, và ta gọi nó là biến phân thứ nhất của $S$ tại $q$.

::: definition def:varp-stationary (Đường cong dừng)
Một đường cong chấp nhận được $q$ là một **đường cong dừng** của $S$ nếu $\delta S(q)[h] = 0$ với mỗi trường $C^1$ $h$ có $h(a) = h(b) = 0$. Một cách tương đương, đạo hàm của $S(q_s)$ tại $s = 0$ bằng $0$ với mỗi biến phân với hai đầu cố định.
:::

::: lean def:varp-stationary
:::

Một tên cũ hơn là đường cực trị. Nếu $S(q)$ là giá trị nhỏ nhất của $S$ trong các đường cong chấp nhận được có hai đầu của $q$, thì $S(q_s)$ có một cực tiểu tại $s = 0$, và $q$ là dừng. Điều ngược lại sai, như @sec:varp-hamilton cho thấy.

::: example ex:varp-not-stationary (Một đường thẳng không dừng)
Cho $S(q) = \frac12\int_0^1 (q'^2 - q^2) \, dt$, cho $q(t) = t$, và cho $h(t) = t(1 - t)$. Theo @eq:varp-first-variation, $\delta S(q)[h] = \int_0^1 (h' - th) \, dt = -\frac1{12}$. Vậy $q$ không dừng. Viết đầy đủ,
$$ S(q + sh) = \tfrac13 - \tfrac1{12} s + \tfrac{3}{20} s^2 , $$
với giá trị nhỏ nhất $\frac13 - \frac{5}{432} = 0.321759$ tại $s = \frac{5}{18}$. Đường cong dừng có cùng hai đầu là $\sin t/\sin 1$ (@sec:varp-hamilton), với giá trị $\frac12\cot 1 = 0.321046$.
:::

::: pitfall pit:varp-regular (Độ dài tại một điểm mà vận tốc bằng không)
Cho $q$ là một đường cong hằng trong mặt phẳng, và cho $q_s = q + sh$ với $h \ne 0$ và $h(a) = h(b) = 0$. Độ dài của $q_s$ là $\lvert s \rvert \int_a^b \lvert h' \rvert \, dt$. Nó không có đạo hàm tại $s = 0$, dù $q$ có độ dài nhỏ nhất. Công thức @eq:varp-first-variation cần $v \ne 0$ dọc theo cả đường cong.
:::

## Bổ đề cơ bản

Một đường cong dừng cho $\int (L_q - \frac{d}{dt}L_v) \cdot h \, dt = 0$ với nhiều trường $h$. Bổ đề sau đây loại bỏ tích phân.

::: lemma lem:varp-fundamental (Bổ đề cơ bản)
Cho $f \colon [a, b] \to \mathbb{R}^n$ liên tục, với $\int_a^b f \cdot h \, dt = 0$ với mỗi hàm trơn $h \colon [a, b] \to \mathbb{R}^n$ triệt tiêu gần $a$ và gần $b$. Khi đó $f = 0$.
:::

::: lean lem:varp-fundamental
:::

Ý tưởng là chọn $h$ là một cái bướu gần một điểm, như trong @fig:varp-bump.

::: figure fig:varp-bump {fig=c8-varp-bump width=0.7}
Chứng minh bổ đề cơ bản. Gần một điểm $t_0$ có $f(t_0) > 0$, hàm $f$ nằm trên $\frac12 f(t_0)$. Một hàm bướu trơn $\beta$ sống ở đó làm cho $\int f\beta \, dt$ dương.
:::

Chứng minh bằng hàm bướu này là @exr:varp-fundamental. Bổ đề chỉ cần các $h$ trơn. Vậy một đường cong đã là dừng khi $\delta S(q)[h] = 0$ với các trường trơn triệt tiêu gần hai đầu, nếu $L_v$ là $C^1$ dọc theo $q$.

::: check chk:varp-first-variation
1. Tìm $\delta S(q)[h]$ với $S(q) = \int_0^1 q'^2 \, dt$ tại $q(t) = t$, và chứng tỏ rằng $q$ là dừng.
2. Chứng tỏ rằng $S(q) = \int_0^1 q \, dt$ không có đường cong dừng nào.
3. Chứng tỏ rằng mọi đường cong $C^1$ đều dừng đối với $S(q) = \int_a^b q\,q' \, dt$, bằng hai cách.
:::
