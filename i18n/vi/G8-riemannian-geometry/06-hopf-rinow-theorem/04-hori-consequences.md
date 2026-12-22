---
title: "Các hệ quả đầu tiên"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/04-hori-consequences.md
source_hash: "2a9fc956"
translator: agent
reviewed_by: ""
---

## Những đa tạp nào là đầy đủ

Một đa tạp liên thông compact là đầy đủ, nên giữa hai điểm bất kỳ có một đường trắc địa ngắn nhất. Nhiều đa tạp không compact cũng đầy đủ.

::: proposition prop:hori-homogeneous (Đa tạp thuần nhất)
Mỗi đa tạp Riemann thuần nhất $M$ là đầy đủ.
:::

::: proof
Cho $p \in M$. Có một $\varepsilon > 0$ sao cho $\exp_p$ xác định trên $B_{2\varepsilon}(0) \subset T_pM$. Một phép đẳng cự $\varphi$ với $\varphi(p) = q$ biến đường trắc địa thành đường trắc địa. Vậy $\exp_q$ xác định trên $B_{2\varepsilon}(0) \subset T_qM$, với cùng một $\varepsilon$ cho mỗi $q$. Do đó một đường trắc địa có tốc độ đơn vị xác định tại một thời điểm $t$ thì xác định đến thời điểm $t + \varepsilon$ và lùi về đến $t - \varepsilon$. Vậy khoảng lớn nhất của nó không có đầu mút hữu hạn nào.
:::

Một mêtric bất biến trái làm cho một nhóm Lie trở thành thuần nhất, nên mêtric này đầy đủ.

::: proposition prop:hori-submanifold (Đa tạp con đóng)
Cho $M$ là một đa tạp Riemann đầy đủ, và cho $N \subseteq M$ là một đa tạp con nhúng và là một tập con đóng. Khi đó $N$ với mêtric cảm sinh là đầy đủ.
:::

::: proof
Một thành phần của $N$ đóng trong $N$, nên nó đóng trong $M$. Do đó ta có thể xem $N$ và $M$ là liên thông. Một đường cong trong $N$ là một đường cong trong $M$ có cùng độ dài, nên $d_M \le d_N$ trên $N$. Cho $(x_k)$ là một dãy Cauchy đối với $d_N$. Nó cũng là một dãy Cauchy đối với $d_M$, nên nó có một giới hạn $x \in M$. Vì $N$ đóng nên $x \in N$. Tôpô của $N$ là tôpô mà $M$ cảm sinh, và $d_N$ cho tôpô này (@thm:tlie-distance-metrizes). Vậy $d_N(x_k, x) \to 0$. Theo @thm:hori-hopf-rinow, $N$ đầy đủ.
:::

Vậy một mặt paraboloid trong $\mathbb{R}^3$ là đầy đủ. Mệnh đề đảo là sai (@exr:hori-closed-subset).

Một đường cong $c \colon [0, \infty) \to M$ rời khỏi mọi tập compact nếu với mỗi tập compact $K \subseteq M$ có một thời điểm $T$ với $c(t) \notin K$ khi $t \ge T$.

::: proposition prop:hori-divergent (Đường cong rời khỏi mọi tập compact)
Một đa tạp Riemann liên thông $M$ là đầy đủ khi và chỉ khi mỗi đường cong trơn từng khúc $c \colon [0, \infty) \to M$ rời khỏi mọi tập compact đều có độ dài vô hạn.
:::

Một đường cong có độ dài hữu hạn nằm mãi trong một hình cầu đóng. Ngược lại, một đường trắc địa dừng lại thì rời khỏi mọi tập compact và có độ dài hữu hạn. Trong @exr:hori-divergent, bạn viết phần chi tiết.

## Nhóm Lie compact

::: corollary cor:hori-group-exp (Ánh xạ mũ của một nhóm compact)
Cho $G$ là một nhóm Lie liên thông compact. Khi đó $\exp \colon T_eG \to G$ là toàn ánh: mỗi phần tử nằm trên một nhóm con một tham số.
:::

::: proof
Theo @prop:rmet-biinvariant, $G$ có một mêtric song bất biến. Theo @prop:rgeo-lie-group, các đường trắc địa của mêtric này qua $e$ là các đường cong $t \mapsto \exp(tX)$. Vì $G$ compact nên mêtric này đầy đủ. Theo @thm:hori-hopf-rinow, mỗi $g \in G$ nằm trên một đường trắc địa qua $e$, nên $g = \exp(X)$ với một $X$ nào đó.
:::

::: example ex:hori-sl2 (Nhóm SL(2, R))
Mỗi mêtric bất biến trái trên $SL(2, \mathbb{R})$ là đầy đủ theo @prop:hori-homogeneous. Vậy mỗi phần tử nằm trên một đường trắc địa qua phần tử đơn vị $1$. Nhưng ánh xạ mũ của nhóm này không phải là toàn ánh (@prop:lgp-sl2-not-onto). Cho
$$ g = \begin{pmatrix} -2 & 0 \\ 0 & -\frac12 \end{pmatrix} , $$
và giả sử $g = \exp(X)$. Khi đó $h = \exp(\frac12 X)$ là một ma trận thực với $h^2 = g$. Nó giao hoán với $g$, và $g$ là ma trận đường chéo với hai trị riêng khác nhau, nên $h$ là ma trận đường chéo. Phần tử đầu tiên $a$ của nó thỏa mãn $a^2 = -2$, và điều này là không thể.

Vậy không có mêtric bất biến trái nào mà mọi đường trắc địa qua $1$ đều là nhóm con một tham số. Nói riêng, nhóm này không có mêtric song bất biến, như trong @exr:rmet-sl2.
:::

## Một nhân tử làm cho mêtric đầy đủ

Một nhân tử đứng trước mêtric có thể dời các điểm bị thiếu ra vô tận, như $1/y^2$ đã làm với nửa mặt phẳng phẳng trong @ex:hori-powers. Trong @fig:hori-conformal, bạn thấy điều này với đĩa.

::: theorem thm:hori-nomizu-ozeki (Nomizu và Ozeki)
Cho $(M, g)$ là một đa tạp Riemann liên thông.

1. Có một hàm trơn $f > 0$ trên $M$ sao cho $f^2 g$ đầy đủ.
2. Có một hàm trơn $f > 0$ trên $M$ sao cho khoảng cách của $f^2 g$ bị chặn.
:::

::: proof
Với một hàm liên tục $\kappa \ge 0$ trên $M$ có một hàm trơn $f > \kappa$. Lấy một phân hoạch đơn vị $(\psi_i)$ có giá compact (@thm:pou-partition-exists), các hằng số $c_i > \max_{\operatorname{supp} \psi_i} \kappa$, và $f = \sum_i c_i \psi_i$.

*Phần 1.* Nếu $g$ đầy đủ, lấy $f = 1$. Cho $g$ không đầy đủ. Với $p \in M$, gọi $\rho(p)$ là supremum của mọi $r > 0$ sao cho $\bar{B}_r(p)$ compact. Số này dương, vì các hình cầu đóng nhỏ là compact. Nó hữu hạn. Nếu không, mọi hình cầu đóng quanh $p$ đều compact, nên mỗi tập đóng và bị chặn đều compact, và $g$ đầy đủ.

Hàm $\rho$ thỏa mãn $|\rho(p) - \rho(q)| \le d(p, q)$. Thật vậy, nếu $0 < r < \rho(p) - d(p, q)$, thì $\bar{B}_r(q)$ là một tập con đóng của $\bar{B}_{r + d(p, q)}(p)$, vốn compact. Vậy $\rho(q) \ge \rho(p) - d(p, q)$. Do đó $\rho$ liên tục, nhưng nó có thể có những chỗ gãy. Chọn một hàm trơn $f > 1/\rho$, và gọi $d'$ là khoảng cách của $g' = f^2 g$. Ta khẳng định rằng
$$ d'(p, q) < \tfrac13 \quad \Longrightarrow \quad d(p, q) < \tfrac12 \rho(p) . $$ {#eq:hori-third}
Cho $c$ là một đường cong từ $p$ có độ dài $\ell = \frac12 \rho(p)$ đối với $g$. Trên $c$ ta có $\rho \le \rho(p) + \ell = \frac32 \rho(p)$, nên $f > \frac{2}{3\rho(p)}$. Vậy độ dài của $c$ đối với $g'$ lớn hơn $\frac{2}{3\rho(p)} \cdot \frac{\rho(p)}{2} = \frac13$. Một đường cong có độ dài đối với $g$ lớn hơn $\ell$ thì có một phần như vậy. Vậy một đường cong từ $p$ đến $q$ có độ dài đối với $g'$ nhỏ hơn $\frac13$ thì có độ dài đối với $g$ nhỏ hơn $\frac12\rho(p)$. Điều này chứng minh @eq:hori-third.

Cho $(x_k)$ là một dãy Cauchy đối với $d'$. Có một $m$ với $d'(x_m, x_k) < \frac13$ với mọi $k \ge m$. Theo @eq:hori-third, các điểm $x_k$ này nằm trong hình cầu đóng của $g$ quanh $x_m$ có bán kính $\frac12\rho(x_m)$, vốn compact. Vậy một dãy con hội tụ, và $(x_k)$ hội tụ. Cả hai khoảng cách cho cùng tôpô của $M$, nên điều này cũng đúng với $d'$. Theo @thm:hori-hopf-rinow, $g'$ đầy đủ.

*Phần 2.* Theo phần 1, ta có thể xem $g$ là đầy đủ, vì tích của hai nhân tử là một nhân tử. Cố định $p \in M$, và chọn một hàm trơn $h$ với $h(x) > d(p, x)$ với mọi $x$. Đặt $f = e^{-h}$. Với $x \in M$, cho $\gamma \colon [0, r] \to M$ là một đường trắc địa ngắn nhất của $g$ có tốc độ đơn vị từ $p$ đến $x$. Khi đó $d(p, \gamma(t)) = t$, nên độ dài của $\gamma$ đối với $f^2 g$ là
$$ \int_0^r e^{-h(\gamma(t))} \, dt \le \int_0^r e^{-t} \, dt < 1 . $$ {#eq:hori-bounded}
Vậy hai điểm bất kỳ có khoảng cách nhỏ hơn $2$ đối với $f^2 g$.
:::

::: figure fig:hori-conformal {fig=g8-hori-conformal width=1.0}
Đĩa đơn vị với hai mêtric. Trên tám tia từ tâm, mỗi chấm đánh dấu thêm một độ dài $1$. (a) Mêtric của mặt phẳng. Mỗi tia dừng lại ở độ dài $1$. Đường tròn có bán kính $\frac12$. (b) Mêtric $4|dx|^2/(1 - |x|^2)^2$, với các đường tròn ở các khoảng cách $1$, $2$, $3$ và $4$ đến tâm. Mỗi tia có độ dài vô hạn.
:::

::: example ex:hori-bounded (Một mêtric bị chặn của mặt phẳng)
Trên $\mathbb{R}^2$, cho $g = |dx|^2/(1 + |x|^2)^2$. Một tia từ $0$ là một đường trắc địa, sai khác tham số, có độ dài $\int_0^\infty \frac{ds}{1 + s^2} = \frac{\pi}{2}$. Vậy hai điểm bất kỳ có khoảng cách nhỏ hơn $\pi$, và $g$ không đầy đủ. Theo @prop:tlie-round-metric, $4g$ là mêtric tròn của mặt cầu đơn vị trong bản đồ của phép chiếu nổi. Vậy $(\mathbb{R}^2, g)$ là mặt cầu bán kính $\frac12$ bỏ đi một điểm.
:::

::: check chk:hori-consequences
1. Đa tạp $\mathbb{R}^n \setminus \{0\}$ với mêtric $|dx|^2/|x|^2$ có thuần nhất không? Nó có đầy đủ không?
2. Cho $M$ compact và $g$ là một mêtric trên $M$. Những mêtric $f^2 g$ nào là đầy đủ?
3. Với nửa mặt phẳng phẳng $y > 0$, hàm $\rho$ là gì, và một nhân tử $f$ với $f > 1/\rho$ là gì?
:::
