---
title: Tôpô yếu-sao
source: content/N7-functional-analysis/07-weak-topologies/04-wtop-weak-star.md
source_hash: "642d4ce7"
translator: agent
reviewed_by: ""
---

Đối ngẫu $X^*$ của một không gian định chuẩn là một không gian định chuẩn, nên nó có tôpô yếu riêng, tức tôpô đầu của mọi $\xi \in X^{**}$. Một họ phiếm hàm nhỏ hơn trên $X^*$ là ảnh $J(X)$ của phép nhúng chính tắc (@def:hahn-bidual): các phép lấy giá trị $f \mapsto f(x)$ tại các điểm $x \in X$. Họ này cho một tôpô thô hơn, và tôpô đó có nhiều tập compact hơn.

::: definition def:wtop-weak-star (Tôpô yếu-sao)
Cho $X$ là một không gian định chuẩn. **Tôpô yếu-sao** của $X^*$ là tôpô đầu của các ánh xạ $f \mapsto f(x)$, với $x \in X$. Một lưới $(f_\alpha)$ trong $X^*$ hội tụ yếu-sao tới $f$ nếu $f_\alpha(x) \to f(x)$ với mỗi $x \in X$.
:::

::: lean def:wtop-weak-star
:::

Như trong Mục 7.2, các tập
$$ V(f_0; x_1, \dots, x_n; \varepsilon) = \{ f \in X^* : |f(x_i) - f_0(x_i)| < \varepsilon \text{ với } i = 1, \dots, n \} $$ {#eq:wtop-basic-star}
với $x_1, \dots, x_n \in X$ và $\varepsilon > 0$ tạo thành một cơ sở của các lân cận yếu-sao của $f_0$. Sự hội tụ của một lưới là sự hội tụ của một lưới các hàm tại mỗi điểm của $X$. Vậy tôpô yếu-sao là tôpô hội tụ điểm trên $X$, thu hẹp về $X^*$. Phép cộng và phép nhân với vô hướng liên tục đối với tôpô này, vì chúng liên tục tại mỗi điểm $x$.

Tôpô yếu-sao là Hausdorff. Nếu $f \ne g$ trong $X^*$, thì $f(x) \ne g(x)$ với một $x \in X$ nào đó, và các tập $V(f; x; \varepsilon)$ và $V(g; x; \varepsilon)$ rời nhau với $\varepsilon = \frac12 |f(x) - g(x)|$. Mỗi ánh xạ $f \mapsto f(x)$ là $J x \in X^{**}$, nên nó liên tục đối với tôpô yếu của $X^*$. Do đó tôpô yếu-sao thô hơn tôpô yếu của $X^*$, và tôpô yếu lại thô hơn tôpô chuẩn. Nếu $J(X) = X^{**}$, thì tôpô yếu và tôpô yếu-sao của $X^*$ trùng nhau.

Hai tôpô này khác nhau trên $\ell^1 = c_0^*$ (@sec:bop-dual). Các vectơ đơn vị $e_n \in \ell^1$ tác động lên $x \in c_0$ bởi $e_n(x) = x_n$, và số này dần tới $0$. Vậy $e_n \to 0$ yếu-sao. Trong tôpô yếu của $\ell^1$, dãy $(e_n)$ không có giới hạn, như @exr:wtop-unit-vectors cho thấy. Vậy tôpô yếu-sao của $\ell^1$ thô hơn thực sự so với tôpô yếu của nó.

## Độ đo

Cho $K$ là một không gian Hausdorff compact. Theo @thm:rmk-dual, mỗi $f \in C(K)^*$ có dạng $f(u) = \int_K u \, d\nu$ với đúng một độ đo Radon có dấu $\nu$ trên $K$, và $\lVert f \rVert = |\nu|(K)$. Ta đồng nhất $f$ với $\nu$, như trong @sec:bop-measures. Khi đó một dãy độ đo $\nu_n$ dần yếu-sao tới $\nu$ đúng khi
$$ \int_K u \, d\nu_n \to \int_K u \, d\nu \qquad \text{với mỗi } u \in C(K) . $$ {#eq:wtop-measures}
Với các độ đo dương, đây là sự hội tụ yếu của độ đo trong @def:rmk-weak-convergence, vì mỗi hàm liên tục trên $K$ đều bị chặn. Theo @prop:rmk-riemann-sums, các tổng Riemann $\frac1n (\delta_{1/n} + \dots + \delta_{n/n})$ dần yếu-sao tới độ đo Lebesgue trên $[0, 1]$.

::: proposition prop:wtop-dirac (Các độ đo Dirac)
Cho $K$ là một không gian Hausdorff compact.

1. Ánh xạ $t \mapsto \delta_t$ từ $K$ vào $C(K)^*$ liên tục đối với tôpô yếu-sao, và nó là một phép đồng phôi từ $K$ lên ảnh của nó.
2. Nếu $s \ne t$, thì $\lVert \delta_s - \delta_t \rVert = 2$.
:::

::: proof
Cho $t_\alpha \to t$ là một lưới hội tụ trong $K$. Với mỗi $u \in C(K)$, $\delta_{t_\alpha}(u) = u(t_\alpha) \to u(t) = \delta_t(u)$, nên $\delta_{t_\alpha} \to \delta_t$ yếu-sao. Theo @thm:fil-continuity-nets, ánh xạ này liên tục. Nó là đơn ánh theo phần 2. Một ánh xạ liên tục và đơn ánh từ một không gian compact vào một không gian Hausdorff là một phép đồng phôi lên ảnh của nó (@thm:tcpt-homeomorphism).

Với phần 2, $|u(s) - u(t)| \le 2 \lVert u \rVert_\infty$, nên $\lVert \delta_s - \delta_t \rVert \le 2$. Bổ đề Urysohn (@thm:ury-urysohn) cho một hàm liên tục $u \colon K \to [-1, 1]$ với $u(s) = 1$ và $u(t) = -1$. Khi đó $(\delta_s - \delta_t)(u) = 2$.
:::

::: lean prop:wtop-dirac
:::

Như vậy, trong $C[0, 1]^*$ các khối lượng điểm $\delta_{1/n}$ dần yếu-sao tới $\delta_0$, trong khi $\lVert \delta_{1/n} - \delta_0 \rVert = 2$ với mỗi $n$. @fig:wtop-dirac cho thấy một hàm $u$ và các giá trị $u(1/n)$.

::: figure fig:wtop-dirac {fig=n7-wtop-dirac width=0.95}
Một hàm liên tục $u$ trên $[0, 1]$, và các khối lượng điểm $\delta_{1/n}$ với $n = 1, \dots, 8$, được vẽ thành các vạch nhọn tại $1/n$. Phép ghép cặp $\delta_{1/n}(u) = u(1/n)$ là độ cao của $u$ phía trên mỗi vạch, và nó dần tới $u(0)$.
:::

## Tập cực

::: definition def:wtop-polar (Tập cực)
Cho $A$ là một tập con của một không gian định chuẩn $X$. **Tập cực** của $A$ là
$$ A^\circ = \{ f \in X^* : |f(x)| \le 1 \text{ với mỗi } x \in A \} . $$
:::

::: lean def:wtop-polar
:::

Tập cực là giao của các tập $\{ f : |f(x)| \le 1 \}$ với $x \in A$. Mỗi tập đó đều đóng yếu-sao và lồi, nên $A^\circ$ đóng yếu-sao và lồi. Một tập lớn hơn có tập cực nhỏ hơn. Tập cực của hình cầu đơn vị đóng là $\overline{B}_X^\circ = \overline{B}_{X^*}$, theo định nghĩa của chuẩn trên $X^*$. Tập cực của hình cầu $\{ \lVert x \rVert \le r \}$ là hình cầu $\{ \lVert f \rVert \le 1/r \}$.

## Phép tách trong đối ngẫu

Một tập lồi đóng yếu-sao của $X^*$ được tách khỏi mỗi điểm nằm ngoài nó bởi một điểm của $X$, chứ không chỉ bởi một điểm của $X^{**}$. Cho $C \subseteq X^*$ là một tập lồi và đóng yếu-sao, và cho $f_0 \in X^* \setminus C$. Khi đó có một $x \in X$ với
$$ \sup_{f \in C} f(x) < f_0(x) . $$ {#eq:wtop-separation}

Để thấy điều này, lấy một tập cơ sở $V(f_0; x_1, \dots, x_n; \varepsilon)$ không giao với $C$. Đặt $Q f = (f(x_1), \dots, f(x_n))$, một ánh xạ tuyến tính từ $X^*$ vào $\mathbb{R}^n$. Khi đó $Q(C)$ lồi, và các điểm của nó có khoảng cách ít nhất là $\varepsilon$ tới $Q f_0$ theo chuẩn max. Vậy $Q f_0$ không thuộc bao đóng $D$ của $Q(C)$, một tập đóng và lồi. Áp dụng @thm:hahn-separation-strict trong $\mathbb{R}^n$ cho các tập $D$ và $\{ Q f_0 \}$, ta được các số $a_1, \dots, a_n$ với $\sup_{y \in D} \sum_i a_i y_i < \sum_i a_i f_0(x_i)$. Điểm $x = \sum_i a_i x_i$ thỏa @eq:wtop-separation, vì $f(x) = \sum_i a_i f(x_i)$.

::: check chk:wtop-weak-star
1. Cho $f_n = n e_n$ trong $\ell^1 = c_0^*$. Dãy $(f_n)$ có hội tụ yếu-sao không? Nó có bị chặn không?
2. Cho $\nu_n$ là độ đo có mật độ $n$ trên $[0, \frac1n]$ và $0$ ở những chỗ khác trong $[0, 1]$. Tìm $\lim_n \int u \, d\nu_n$ với $u \in C[0, 1]$, và giới hạn yếu-sao của $\nu_n$.
3. Tìm tập cực của tập $\{ e_1, e_2 \}$ trong $(\mathbb{R}^2)^*$, khi viết các phiếm hàm $f(x) = a x_1 + b x_2$ thành các điểm $(a, b)$.
:::
