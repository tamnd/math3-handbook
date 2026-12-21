---
title: Hội tụ đều và hội tụ trên các tập compact
source: content/G1-topology/12-function-spaces/02-fsp-uniform.md
source_hash: "b2efd54b"
translator: agent
reviewed_by: ""
---

Cho $(Y, d)$ là một không gian mêtric. N3 đo khoảng cách giữa hai ánh xạ bằng khoảng cách lớn nhất giữa các giá trị của chúng (@def:nsp-uniform-convergence). Khoảng cách lớn nhất này có thể vô hạn, nên ta chặn $d$ tại $1$. Trên $Y^X$ ta đặt
$$ \rho(f, g) = \sup_{x \in X} \min \bigl( d(f(x), g(x)), 1 \bigr) . $$
Đây là một mêtric, gọi là *mêtric đều*, và một dãy hội tụ theo mêtric này khi và chỉ khi nó [[uniform-convergence-metric|hội tụ đều]]. Tôpô của nó là *tôpô hội tụ đều*. Một hình cầu quanh $f$ là một dải quanh đồ thị của $f$ (@fig:fsp-uniform). Nếu $X$ là một không gian tôpô thì giới hạn đều của các ánh xạ liên tục là liên tục (@thm:nsp-uniform-limit), nên $C(X, Y)$ đóng trong $Y^X$ đối với mêtric này.

::: figure fig:fsp-uniform {fig=g1-fsp-uniform width=0.7}
Một hình cầu bán kính $\varepsilon$ quanh $f$ theo mêtric đều: đó là các ánh xạ có đồ thị nằm trong dải cao $2 \varepsilon$ quanh đồ thị của $f$, trên cả đường thẳng. Ánh xạ $g$ nằm trong dải trên $[-3, 3]$ và ra khỏi dải ở xa, nên nó không thuộc hình cầu.
:::

Với các ánh xạ trên $\mathbb{R}$, mêtric đều đòi hỏi quá nhiều. Các ánh xạ $f_n(x) = x/n$ hội tụ về $0$ tại mỗi điểm và hội tụ đều trên mỗi khoảng bị chặn, nhưng $\rho(f_n, 0) = 1$ với mọi $n$. Có một tôpô thứ ba nằm giữa hai tôpô trên.

::: definition def:fsp-compact-convergence (Tôpô hội tụ compact)
Cho $X$ là một không gian tôpô và $(Y, d)$ là một không gian mêtric. Với $f \in Y^X$, một tập compact $K \subseteq X$ và $\varepsilon > 0$, đặt
$$ B_K(f, \varepsilon) = \Bigl\{ g \in Y^X : \sup_{x \in K} d(f(x), g(x)) < \varepsilon \Bigr\} . $$
**Tôpô hội tụ compact** trên $Y^X$ là tôpô có các tập $B_K(f, \varepsilon)$ làm một cơ sở.
:::

::: lean def:fsp-compact-convergence
:::

Các tập này lập thành một cơ sở. Nếu $g \in B_K(f, \varepsilon)$, đặt $\delta = \varepsilon - \sup_K d(f, g) > 0$. Khi đó $B_K(g, \delta) \subseteq B_K(f, \varepsilon)$ theo bất đẳng thức tam giác. Vậy với $g$ thuộc $B_{K_1}(f_1, \varepsilon_1) \cap B_{K_2}(f_2, \varepsilon_2)$, và các số $\delta_1$, $\delta_2$ tìm theo cách này, tập $B_{K_1 \cup K_2}(g, \min(\delta_1, \delta_2))$ nằm trong giao. Một lưới $f_i$ hội tụ về $f$ theo tôpô này khi và chỉ khi nó hội tụ đều trên mỗi tập compact. Vậy $f_n(x) = x/n$ hội tụ về $0$ (@fig:fsp-compact).

::: figure fig:fsp-compact {fig=g1-fsp-compact width=0.7}
Một lân cận cơ sở $B_K(f, \varepsilon)$ của tôpô hội tụ compact, với $K = [-2, 2]$. Chỉ phần dải nằm trên $K$ là có ý nghĩa. Ánh xạ $g$ ra khỏi dải ở ngoài $K$ mà vẫn nằm trong lân cận.
:::

::: proposition prop:fsp-comparison (So sánh các tôpô)
Cho $X$ là một không gian tôpô và $(Y, d)$ là một không gian mêtric. Trên $Y^X$,
$$ \text{hội tụ điểm} \subseteq \text{hội tụ compact} \subseteq \text{đều} . $$
Nếu $X$ compact thì hai tôpô sau bằng nhau. Nếu mỗi tập compact của $X$ là hữu hạn, chẳng hạn khi $X$ rời rạc, thì hai tôpô đầu bằng nhau.
:::

::: proof
Cho $f \in \{ g : g(x) \in U \}$, và lấy $\varepsilon$ với $B(f(x), \varepsilon) \subseteq U$. Khi đó $B_{\{ x \}}(f, \varepsilon)$ nằm trong tập tiền cơ sở này, nên tôpô hội tụ điểm thô hơn. Cho $g \in B_K(f, \varepsilon)$ và $\delta$ như trên. Nếu $\rho(g, h) < \min(\delta, 1)$ thì $d(g(x), h(x)) < \delta$ với mọi $x$, nên $h \in B_K(g, \delta) \subseteq B_K(f, \varepsilon)$. Vậy tôpô hội tụ compact thô hơn tôpô hội tụ đều. Nếu $X$ compact và $\varepsilon \le 1$ thì hình cầu đều bán kính $\varepsilon$ quanh $f$ là $B_X(f, \varepsilon)$. Nếu $K = \{ x_1, \dots, x_k \}$ hữu hạn thì $B_K(f, \varepsilon)$ là tập cơ sở của tôpô hội tụ điểm cho bởi các hình cầu $B(f(x_i), \varepsilon)$.
:::

Mỗi ánh xạ liên tục thì liên tục trên mỗi tập compact, và giới hạn đều của các ánh xạ liên tục trên $K$ là liên tục trên $K$. Vậy giới hạn của một lưới các ánh xạ liên tục theo tôpô hội tụ compact là liên tục trên mỗi tập compact. Nếu $X$ compact địa phương thì mỗi điểm có một lân cận compact, và giới hạn như vậy liên tục trên $X$. Vậy khi $X$ compact địa phương, tập $C(X, Y)$ đóng trong $Y^X$ đối với tôpô này.

::: check chk:fsp-uniform
1. Trên $C(\mathbb{R}, \mathbb{R})$, dãy $f_n(x) = \sin(x/n)$ có hội tụ đều về $0$ không? Có hội tụ theo tôpô hội tụ compact không?
2. Trên $C([0, 1], \mathbb{R})$, các ánh xạ $x^n$ có hội tụ theo tôpô hội tụ compact không?
3. Hãy cho một tập compact $K$ và một số $\varepsilon$ sao cho $B_K(0, \varepsilon)$ nằm trong lân cận hội tụ điểm $\{ g : |g(1)| < 1, |g(2)| < 3 \}$ của $0$ trong $\mathbb{R}^{\mathbb{R}}$.
:::
