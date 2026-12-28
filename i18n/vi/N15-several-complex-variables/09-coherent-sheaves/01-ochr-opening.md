---
title: "Các quan hệ"
source: content/N15-several-complex-variables/09-coherent-sheaves/01-ochr-opening.md
source_hash: "1661b7cb"
translator: agent
reviewed_by: ""
---

Cho $f_1, \dots, f_q$ là các hàm chỉnh hình trên một tập mở $\Omega \subseteq \mathbb{C}^n$. Một *quan hệ* giữa các hàm này trên một tập mở $U \subseteq \Omega$ là một vectơ $(a_1, \dots, a_q)$ các hàm chỉnh hình trên $U$ với $a_1f_1 + a_2f_2 + \dots + a_qf_q = 0$.

Nếu $a$ và $b$ là các quan hệ và $h$ chỉnh hình trên $U$, thì $a + b$ và $ha$ cũng là các quan hệ. Vậy các quan hệ trên $U$ tạo thành một môđun trên vành $\mathcal{O}(U)$. Tương tự, các quan hệ giữa các mầm của các $f_i$ tại một điểm $c$ tạo thành một môđun trên $\mathcal{O}_{n, c}$.

::: example ex:ochr-two (Hai và ba hàm)
*Cặp $(z, w)$.* Cho $(a, b)$ là một quan hệ giữa các mầm tại $c \in \mathbb{C}^2$, tức là $az = -bw$. Mầm của $w$ tại $c$ là một phần tử nguyên tố hoặc một phần tử khả nghịch, và trong trường hợp thứ nhất nó không chia hết $z$. Vậy $a = hw$ với một mầm $h$ nào đó. Khi đó $hwz = -bw$ và $b = -hz$. Do đó tại mỗi điểm $c$ ta có

$$ (a, b) = h \cdot (w, -z) . $$ {#eq:ochr-pair}

*Bộ ba $(z^2, zw, w^2)$.* Hai quan hệ là $(w, -z, 0)$ và $(0, w, -z)$. Cho $(a, b, e)$ là một quan hệ bất kỳ tại $c$. Từ $az^2 + bzw + ew^2 = 0$, ta thấy $z$ chia hết $ew^2$, nên $e = -hz$ với một mầm $h$. Ta trừ đi $h \cdot (0, w, -z)$. Phần còn lại là $(a, b - hw, 0)$ với $az^2 + (b - hw)zw = 0$, nên $az + (b - hw)w = 0$. Theo @eq:ochr-pair, phần này là một bội của $(w, -z, 0)$. Vậy

$$ (a, b, e) = g \cdot (w, -z, 0) + h \cdot (0, w, -z) . $$ {#eq:ochr-triple}

Hai quan hệ này sinh ra mọi quan hệ khác, tại mỗi điểm $c \in \mathbb{C}^2$.
:::

Trong cả hai trường hợp, ta có một danh sách hữu hạn các quan hệ sinh ra mọi quan hệ giữa các mầm tại *mỗi* điểm. Nói chung, có hai câu hỏi.

1. *Tại một điểm.* Các quan hệ giữa các mầm tại $c$ là một môđun con của $\mathcal{O}_{n, c}^q$. Vành này là vành Noether theo @thm:wprp-noetherian. Vậy theo @prop:noeth-fg-module, hữu hạn quan hệ sinh ra môđun con này.
2. *Tại các điểm ở gần.* Hữu hạn quan hệ trong câu hỏi 1 là các vectơ gồm các hàm ở gần $c$. Cho $c'$ là một điểm ở gần $c$. Các mầm của những quan hệ này tại $c'$ có sinh ra mọi quan hệ tại $c'$ không? Một quan hệ tại $c'$ là một vectơ gồm các hàm ở gần $c'$, và không nhất thiết xác định tại $c$. Vậy câu trả lời cho câu hỏi 1 không nói gì về quan hệ đó.

Đối với cặp và bộ ba ở trên, câu trả lời là “có”, nhờ một phép tính trực tiếp. Với $n = 1$, câu trả lời cũng là “có”. Ở gần $c$, ta có $f_i = (z - c)^{m_i}u_i$ với các hàm $u_i$ không có không điểm, nếu ta bỏ đi các hàm bằng $0$ ở gần $c$. Gọi $m_1$ là số mũ nhỏ nhất. Khi đó $f_i = g_if_1$ với $g_i$ chỉnh hình ở gần $c$, và tại mỗi điểm ở gần, các quan hệ với $a_1 = -\sum_{i > 1} a_ig_i$ là tất cả các quan hệ.

Các hàm trơn cho thấy ở đây thật sự có điều cần chứng minh.

::: example ex:ochr-smooth (Một hàm trơn có quá nhiều quan hệ)
Đặt $\varphi(x) = e^{-1/x}$ với $x > 0$ và $\varphi(x) = 0$ với $x \le 0$. Đây là một hàm trơn trên $\mathbb{R}$. Gọi $\mathcal{E}_0$ là vành các mầm hàm trơn tại $0$, và gọi $J = \{\psi \in \mathcal{E}_0 : \psi\varphi = 0\}$ là tập các quan hệ của riêng hàm $\varphi$. Với $x > 0$, ta có $\varphi(x) \ne 0$. Vậy $J$ gồm các mầm bằng $0$ với mọi $x > 0$ nhỏ. Chẳng hạn $\varphi(-x) \in J$, nên $J \ne 0$.

Cho $\psi \in J$. Do tính liên tục, $\psi(0) = 0$, nên $\psi = xg$ với một hàm trơn $g$, theo @prop:tgt-hadamard. Với $x > 0$ nhỏ, ta cũng có $g(x) = 0$, nên $g \in J$. Do đó $J = xJ$. Mầm $x$ thuộc iđêan tối đại của vành địa phương $\mathcal{E}_0$. Nếu $J$ có hữu hạn phần tử sinh, thì $J = 0$ theo bổ đề Nakayama (@thm:jrad-nakayama). Vậy $J$ không hữu hạn sinh.
:::

Các đường cong ở bên phải của @fig:ochr-relations là $\varphi$ và $\varphi(-x)$. Từ $\psi \ne 0$, ta được các quan hệ $\psi/x, \psi/x^2, \dots$, và không quan hệ nào trong số này là bội của các quan hệ đứng trước nó.

::: check chk:ochr-opening
1. Tìm hai quan hệ sinh ra mọi quan hệ của bộ ba $(z, w, z + w)$ tại mỗi điểm của $\mathbb{C}^2$.
2. Tìm mọi $\psi \in \mathcal{E}_0$ với $\psi(x) \cdot x = 0$ ở gần $0$. Có gì khác với @ex:ochr-smooth?
:::
