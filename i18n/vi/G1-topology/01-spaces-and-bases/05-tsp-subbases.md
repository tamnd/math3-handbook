---
title: Tiền cơ sở và tôpô thứ tự
source: content/G1-topology/01-spaces-and-bases/05-tsp-subbases.md
source_hash: "b0bc23cc"
translator: agent
reviewed_by: ""
---

Một cơ sở phải tuân theo quy tắc về giao. Một tiền cơ sở thì không cần, và dù vậy nó vẫn cho một tôpô.

::: definition def:tsp-subbasis (Tiền cơ sở)
Một **tiền cơ sở** trên một tập $X$ là một họ $\mathcal{S}$ các tập con của $X$. Tôpô sinh bởi $\mathcal{S}$ là tôpô sinh bởi họ $\mathcal{B}$ các giao hữu hạn $S_1 \cap \dots \cap S_k$ của các phần tử của $\mathcal{S}$, với $k \ge 0$. Giao rỗng, ứng với $k = 0$, là $X$.
:::

::: lean def:tsp-subbasis
:::

::: proposition prop:tsp-subbasis-generates (Tiền cơ sở sinh ra tôpô)
Họ $\mathcal{B}$ các giao hữu hạn của các phần tử của $\mathcal{S}$ là một cơ sở. Tôpô mà nó sinh ra là tôpô thô nhất trên $X$ chứa $\mathcal{S}$.
:::

::: proof
Tính chất 1 của một cơ sở đúng, vì $X \in \mathcal{B}$. Giao của hai giao hữu hạn là một giao hữu hạn, nên tính chất 2 đúng với $B_3 = B_1 \cap B_2$. Một tôpô chứa $\mathcal{S}$ thì chứa mỗi giao hữu hạn các phần tử của nó, và do đó chứa mỗi hợp của các giao này. Theo @thm:tsp-basis-criterion, các hợp này là các tập mở của tôpô được sinh ra.
:::

::: lean prop:tsp-subbasis-generates
:::

::: definition def:tsp-order-topology (Tôpô thứ tự)
Cho $X$ là một tập với một thứ tự toàn phần $<$ và có ít nhất hai điểm. **Tôpô thứ tự** trên $X$ là tôpô sinh bởi tiền cơ sở gồm các tia mở $(a, \to) = \{x : x > a\}$ và $(\leftarrow, b) = \{x : x < b\}$ với $a, b \in X$.
:::

::: lean def:tsp-order-topology
:::

Cơ sở gồm các giao hữu hạn chứa các tia, $X$ và các khoảng mở $(a, b)$. Nếu $X$ có một phần tử nhỏ nhất $m$, thì các khoảng $[m, b) = (\leftarrow, b)$ là mở. Trên $\mathbb{R}$, các khoảng mở là một cơ sở, nên tôpô thứ tự là tôpô chuẩn. Trên $\mathbb{Z}$, mỗi $\{n\} = (n - 1, n + 1)$ là mở, nên tôpô thứ tự là rời rạc.

::: example ex:tsp-ordered-square (Hình vuông có thứ tự)
Sắp thứ tự hình vuông $[0, 1]^2$ theo thứ tự từ điển: $(s, t) < (s', t')$ khi $s < s'$, hoặc $s = s'$ và $t < t'$. Gọi không gian này với tôpô thứ tự của nó là hình vuông có thứ tự. Nếu $p_1 < q_1$, thì khoảng từ $p$ đến $q$ là một dải các đoạn thẳng đứng với hai nửa đoạn ở hai đầu. Nếu $t < u$, khoảng từ $(s, t)$ đến $(s, u)$ là đoạn thẳng đứng $\{s\} \times (t, u)$ (@fig:tsp-ordered-square). Vậy với mỗi $s$, tập $\{s\} \times (0, 1)$ là mở, và đây là không đếm được các tập mở khác rỗng rời nhau. Một họ đếm được các tập chỉ gặp được đếm được trong số chúng, nên hình vuông có thứ tự không có cơ sở đếm được, khác với $[0, 1]^2$ trong mặt phẳng.
:::

::: figure fig:tsp-ordered-square {fig=g1-tsp-ordered-square width=0.7}
Hai khoảng mở trong hình vuông có thứ tự. Bên trái: khoảng từ $p$ đến $q$ khi $p_1 < q_1$. Bên phải: khoảng từ $(s, t)$ đến $(s, u)$, một đoạn thẳng đứng.
:::

::: example ex:tsp-omega-one (Các số thứ tự nhỏ hơn $\omega_1$)
Cho $\omega_1$ là số thứ tự không đếm được đầu tiên, và cho tập $[0, \omega_1)$ các số thứ tự đếm được tôpô thứ tự của nó. Một số kế tiếp $\beta + 1$ là cô lập: $\{\beta + 1\} = (\beta, \beta + 2)$ là mở. Số thứ tự $0$ cũng cô lập, vì $\{0\} = [0, 1)$. Một số thứ tự giới hạn $\lambda$ không cô lập. Mỗi tập mở quanh $\lambda$ chứa một khoảng $(\beta, \lambda]$ với $\beta < \lambda$, và do đó chứa vô hạn số thứ tự nhỏ hơn. Vậy các số thứ tự giới hạn là các điểm giới hạn của $[0, \omega_1)$. Không gian này còn trở lại trong Chương 5 và 6.
:::

::: check chk:tsp-subbases
1. Các tia $(a, \infty)$ sinh ra tôpô nào trên $\mathbb{R}$ khi làm một tiền cơ sở? Các tia đóng $[a, \infty)$ và $(-\infty, b]$ sinh ra tôpô nào?
2. Trong $[0, \omega_1)$, tập các số thứ tự giới hạn có đóng không?
3. Dãy $(1/2 + 1/n, 0)$ có hội tụ trong hình vuông có thứ tự không? Nếu có, nó hội tụ tới điểm nào?
:::
