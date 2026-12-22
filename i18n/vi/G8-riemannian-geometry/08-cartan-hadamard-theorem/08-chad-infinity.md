---
title: "Mặt cầu ở vô cực"
source: content/G8-riemannian-geometry/08-cartan-hadamard-theorem/08-chad-infinity.md
source_hash: "ea364ddf"
translator: agent
reviewed_by: ""
---

Trong một đa tạp Hadamard, mỗi đường trắc địa $c \colon [0, \infty) \to H$ có tốc độ đơn vị là ngắn nhất giữa hai điểm bất kỳ của nó, nên nó là một [[geodesic-ray|tia]]. Các tia luôn ở gần nhau thì có cùng một đầu ở vô cực.

::: definition def:chad-boundary (Các điểm ở vô cực)
Hai tia $c, c'$ trong $H$ là *tiệm cận* với nhau nếu $d(c(t), c'(t))$ bị chặn với $t \ge 0$. Đây là một quan hệ tương đương. Tập $H(\infty)$ gồm các lớp của nó là **mặt cầu ở vô cực** của $H$, và $c(\infty)$ là lớp của $c$.
:::

Trong $\mathbb{R}^n$, các tia $t \mapsto x + tu$ và $t \mapsto x' + tu'$ tiệm cận với nhau khi và chỉ khi $u = u'$. Vậy một điểm ở vô cực là một hướng.

::: proposition prop:chad-rays (Một tia từ mỗi điểm)
Cho $p \in H$ và $\xi \in H(\infty)$. Có đúng một tia từ $p$ trong lớp $\xi$. Nếu $c$ là một tia trong $\xi$, thì tia $\sigma$ từ $p$ thỏa mãn $d(\sigma(t), c(t)) \le d(p, c(0))$ với mọi $t \ge 0$.
:::

*Ý tưởng:* nối $p$ với các điểm $c(s)$ rồi cho $s \to \infty$. Bất đẳng thức cosin cho thấy rằng các hướng hội tụ.

::: proof
*Nhiều nhất một tia.* Nếu $\sigma, \sigma'$ là các tia tiệm cận từ $p$, thì $d(\sigma(t), \sigma'(t))$ là lồi, bị chặn, và bằng $0$ tại $t = 0$. Một hàm lồi bị chặn trên $[0, \infty)$ không tăng, nên nó bằng $0$.

*Sự hội tụ.* Đặt $D = d(p, c(0))$, đặt $r_s = d(p, c(s))$, và cho $v_s \in T_pH$ là vectơ đơn vị của đường trắc địa $\sigma_s$ từ $p$ đến $c(s)$. Theo bất đẳng thức tam giác, $|r_s - s| \le D$. Cho $D < s < t$. Tam giác $p, c(s), c(t)$ có các cạnh $r_s, r_t, t - s$. Vì $2 \cos \gamma = 2 - |v_s - v_t|^2$ với góc $\gamma$ giữa $v_s$ và $v_t$, @thm:chad-cosine cho $(t - s)^2 \ge (r_t - r_s)^2 + r_s r_t |v_s - v_t|^2$. Ta có $(t - s) - (r_t - r_s) \le 2D$, và $(t - s) + (r_t - r_s) \le 2(t - s)$. Vậy
$$ |v_s - v_t|^2 \le \frac{4D(t - s)}{(s - D)(t - D)} \le \frac{4D}{s - D} . $$ {#eq:chad-cauchy}
Do đó $v_s$ hội tụ khi $s \to \infty$ đến một vectơ đơn vị $v$. Đặt $\sigma(u) = \exp_p(uv)$.

*Lớp.* Các đường trắc địa $\tau \mapsto \sigma_s(r_s \tau)$ và $\tau \mapsto c(s\tau)$ trên $[0, 1]$ có khoảng cách $D$ tại $\tau = 0$ và $0$ tại $\tau = 1$. Theo @prop:chad-convex, khoảng cách ở giữa không quá $D$. Với $\tau = \frac{u}{s}$, điều này cho $d(\sigma_s(u), c(u)) \le D + u|1 - \frac{r_s}{s}| \le D + \frac{uD}{s}$. Khi $s \to \infty$, ta được $d(\sigma(u), c(u)) \le D$.
:::

Vậy với mỗi $p$, mặt cầu đơn vị $S_pH = \{v \in T_pH : |v| = 1\}$ được ánh xạ song ánh lên $H(\infty)$, trong đó $v \mapsto$ lớp của $t \mapsto \exp_p(tv)$. Ta trang bị cho $H(\infty)$ tôpô mà với nó ánh xạ này là một phép đồng phôi.

::: proposition prop:chad-boundary-topology (Tôpô)
Tôpô của $H(\infty)$ không phụ thuộc vào $p$. Vậy $H(\infty)$ đồng phôi với $S^{n-1}$, và mỗi phép đẳng cự của $H$ tác động lên nó bằng một phép đồng phôi.
:::

::: proof
Cho $p, q \in H$ và $D = d(p, q)$. Với $v \in S_pH$ và $s > D$, cho $h_s(v) \in S_qH$ là vectơ đơn vị tại $q$ hướng về $\exp_p(sv)$. Nó phụ thuộc liên tục vào $v$. Dùng @eq:chad-cauchy với $t \to \infty$ và với $q$ thay cho $p$. Giới hạn $h(v)$ của nó thỏa mãn $|h_s(v) - h(v)|^2 \le \frac{4D}{s - D}$ với mọi $v$. Vậy $h \colon S_pH \to S_qH$ là một giới hạn đều của các ánh xạ liên tục, và nó liên tục. Nó là phép đổi điểm gốc. Ánh xạ ngược của nó là phép đổi từ $q$ sang $p$, và phép đổi này liên tục theo cùng cách đó.

Một phép đẳng cự $\varphi$ biến các tia tiệm cận thành các tia tiệm cận. Với các điểm gốc $p$ và $\varphi(p)$, nó tác động lên $H(\infty)$ như $d\varphi_p \colon S_pH \to S_{\varphi(p)}H$.
:::

Trong @fig:chad-infinity, các tia cùng một lớp có cùng một đầu ở vô cực.

::: figure fig:chad-infinity {fig=g8-chad-infinity width=1.0}
(a) Các tia của $\mathbb{H}^2$ từ năm điểm trong cùng một lớp, với các điểm ở các thời điểm $0, 1, 2, 3$. Chúng tiến đến $\xi$. Tia nét đứt từ $p$ tiến đến $\eta$. Tia từ $p$ đến $\xi$ và tia xuất phát ở phía trên nó cách nhau các khoảng $2.28$, $0.99$, $0.38$, $0.14$ và $0.055$ ở các thời điểm từ $0$ đến $4$. (b) Các tia tiệm cận trong mặt phẳng là song song, với khoảng cách không đổi.
:::

::: proposition prop:chad-ball-model (Không gian hyperbolic)
Trong mô hình quả cầu của $\mathbb{H}^n$, mỗi tia $c$ hội tụ trong $\mathbb{R}^n$ đến một điểm của mặt cầu đơn vị $S^{n-1}$. Hai tia tiệm cận với nhau khi và chỉ khi chúng có cùng giới hạn, và $c(\infty) \mapsto \lim c(t)$ là một phép đồng phôi $\mathbb{H}^n(\infty) \to S^{n-1}$.
:::

::: proof
Các tia từ tâm $0$ của quả cầu là $\sigma(t) = \tanh(\frac{t}{2}) u$ với $|u| = 1$, và chúng tiến đến $u$. Cho $c$ là một tia và $\sigma$ là tia từ $0$ tiệm cận với nó, với $d(\sigma(t), c(t)) \le D$. Theo @ex:rmet-hyperbolic-distance,
$$ 2|\sigma(t) - c(t)|^2 = (\cosh d(\sigma(t), c(t)) - 1)(1 - |\sigma(t)|^2)(1 - |c(t)|^2) \le \cosh(D) \, (1 - |\sigma(t)|^2) \to 0 . $$
Vậy $c(t) \to u$. Hai tia tiệm cận với nhau khi và chỉ khi chúng có cùng $\sigma$, tức là cùng $u$. Với điểm gốc $0$, ánh xạ $c(\infty) \mapsto u$ là ánh xạ đồng nhất của $S^{n-1}$, sai khác một nhân tử giữa mêtric tại $0$ và mêtric của $\mathbb{R}^n$. Vậy nó là một phép đồng phôi.
:::

Tác động ở vô cực phân biệt các phép đẳng cự của @ex:chad-plane-isometries. Trong nửa mặt phẳng, các điểm ở vô cực là $\mathbb{R} \cup \{\infty\}$. Ánh xạ $z \mapsto 4z$ cố định hai điểm trong số đó, $0$ và $\infty$, còn $z \mapsto z + 1$ chỉ cố định $\infty$. Ánh xạ $z \mapsto -1/z$ không cố định điểm nào. Nếu độ cong không lớn hơn $-1$, thì hai điểm khác nhau ở vô cực là hai đầu của đúng một đường trắc địa (@exr:chad-join). Trong mặt phẳng, chỉ các hướng ngược nhau là hai đầu của một đường trắc địa, và khi đó là của vô số đường.

::: check chk:chad-infinity
1. Các phép tịnh tiến của $\mathbb{R}^n$ tác động lên $\mathbb{R}^n(\infty)$ như thế nào?
2. Tập $\mathbb{R}(\infty)$ có bao nhiêu điểm?
3. Cho $\varphi$ là một phép đẳng cự có trục của $H$. Nêu hai điểm của $H(\infty)$ mà nó cố định.
:::
