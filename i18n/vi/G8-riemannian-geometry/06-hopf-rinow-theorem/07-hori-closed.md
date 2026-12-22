---
title: "Tia, đường thẳng và đường trắc địa đóng"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/07-hori-closed.md
source_hash: "9b2b4518"
translator: agent
reviewed_by: ""
---

## Các tia

::: definition def:hori-ray (Tia và đường thẳng)
Cho $M$ là một đa tạp Riemann liên thông. Một **tia trắc địa** là một đường trắc địa $\gamma \colon [0, \infty) \to M$ có tốc độ đơn vị và ngắn nhất giữa hai điểm bất kỳ của nó: $d(\gamma(s), \gamma(t)) = |s - t|$ với mọi $s, t \ge 0$. Một **đường thẳng trắc địa** là một đường trắc địa $\gamma \colon \mathbb{R} \to M$ có cùng tính chất đó với mọi $s, t \in \mathbb{R}$.
:::

Trong $\mathbb{R}^n$ và $\mathbb{H}^n$, mỗi đường trắc địa có tốc độ đơn vị là một đường thẳng trắc địa. Trên mặt trụ $S^1 \times \mathbb{R}$, một đường trắc địa đi vòng quanh mặt trụ không phải là một tia, vì sau nửa vòng thì đi phía bên kia ngắn hơn. Các đường sinh $\{\theta\} \times \mathbb{R}$ là các đường thẳng trắc địa. Một đa tạp compact không có tia nào, vì khoảng cách của nó bị chặn.

::: proposition prop:hori-ray (Sự tồn tại của tia)
Cho $M$ đầy đủ, liên thông và không compact. Khi đó có một tia xuất phát tại mỗi điểm $p \in M$.
:::

::: proof
Theo phần (b) của @thm:hori-hopf-rinow, $M$ không bị chặn. Vậy có các điểm $q_k$ với $r_k = d(p, q_k) \to \infty$. Gọi $t \mapsto \exp_p(tv_k)$, $0 \le t \le r_k$, với $|v_k| = 1$ là một đường trắc địa ngắn nhất từ $p$ đến $q_k$. Mặt cầu đơn vị của $T_pM$ là compact. Vậy ta có thể chuyển sang một dãy con với $v_k \to v$. Cho $s, t \ge 0$. Với $k$ lớn, ta có $r_k \ge s, t$, nên $d(\exp_p(sv_k), \exp_p(tv_k)) = |s - t|$. Ánh xạ $\exp_p$ và khoảng cách đều liên tục. Do đó $d(\exp_p(sv), \exp_p(tv)) = |s - t|$, và $t \mapsto \exp_p(tv)$ là một tia.
:::

Một đường thẳng trắc địa không nhất thiết tồn tại. Đa tạp có một đường như vậy nếu một tập compact cắt nó thành các phần, trong đó có hai phần không bị chặn (@exr:hori-line).

## Đường trắc địa đóng

::: definition def:hori-closed-geodesic (Đường trắc địa đóng)
Một **đường trắc địa đóng** là một đường trắc địa $\gamma \colon \mathbb{R} \to M$ không hằng và có một chu kỳ $T > 0$: $\gamma(t + T) = \gamma(t)$ với mọi $t$. Độ dài của nó là độ dài trên chu kỳ nhỏ nhất.
:::

Nó không có chỗ gãy tại $\gamma(0) = \gamma(T)$. Một đường trắc địa chỉ quay về điểm xuất phát của nó thì có thể có một chỗ gãy ở đó.

Một vòng kín là một ánh xạ liên tục $c \colon [0, 1] \to M$ với $c(0) = c(1)$. Hai vòng kín là đồng luân tự do với nhau nếu có một đồng luân giữa chúng gồm toàn các vòng kín. Điểm gốc có thể di chuyển. Các lớp ở đây là các lớp đồng luân tự do. Một lớp là tầm thường nếu nó chứa một vòng kín hằng.

::: lemma lem:hori-near-loops (Các vòng kín gần nhau)
Cho $M$ là một đa tạp Riemann liên thông compact. Có một $\delta > 0$ với các tính chất sau.

1. Với $d(x, y) < \delta$ có đúng một đường trắc địa ngắn nhất $[0, 1] \to M$ từ $x$ đến $y$, và vận tốc $V(x, y) \in T_xM$ của nó tại $x$ là một hàm trơn của $(x, y)$.
2. Nếu các vòng kín $c_0, c_1$ thỏa mãn $d(c_0(t), c_1(t)) < \delta$ với mọi $t$, thì chúng đồng luân tự do với nhau. Một vòng kín có độ dài nhỏ hơn $\delta$ nằm trong lớp tầm thường.
:::

::: proof
Phủ $M$ bằng các tập $W$ của @lem:rgeo-uniformly-normal. Không gian compact $M$ có một số Lebesgue $\delta$ đối với phủ này: hai điểm với $d(x, y) < \delta$ nằm trong cùng một $W$. Theo @thm:rgeo-locally-shortest, có đúng một đường trắc địa ngắn nhất từ $x$ đến $y$, và nó là $\exp_x(tv)$ với vectơ $v$ của bổ đề. Điều này chứng minh phần 1. Với phần 2, đồng luân là $H(s, t) = \exp_{c_0(t)}(s \, V(c_0(t), c_1(t)))$. Nó liên tục, và mỗi $H(s, \cdot)$ là một vòng kín. Một vòng kín $c$ có độ dài nhỏ hơn $\delta$ thỏa mãn $d(c(t), c(0)) < \delta$ với mọi $t$, nên nó đồng luân với một vòng kín hằng.
:::

::: theorem thm:hori-closed-geodesic (Các vòng kín ngắn nhất của một lớp)
Cho $M$ là một đa tạp Riemann liên thông compact, và cho $\mathcal{C}$ là một lớp đồng luân tự do không tầm thường của các vòng kín. Khi đó $\mathcal{C}$ chứa một vòng kín có độ dài nhỏ nhất. Mỗi vòng kín như vậy là một đường trắc địa đóng, nếu nó có tốc độ không đổi.
:::

::: proof
*Ý tưởng: theo định lý Ascoli, có một giới hạn của các vòng kín có độ dài tiến đến infimum. Một chỗ gãy của giới hạn sẽ cho một vòng kín ngắn hơn.*

Lấy $\delta$ từ @lem:hori-near-loops, và gọi $\ell$ là infimum của độ dài các vòng kín của $\mathcal{C}$.

*Đường trắc địa gấp khúc.* Cho $c \in \mathcal{C}$. Chọn một phân hoạch sao cho ảnh của mỗi phần $[t_{i-1}, t_i]$ có đường kính nhỏ hơn $\frac{\delta}{2}$. Thay mỗi phần bằng đường trắc địa ngắn nhất giữa hai đầu mút của nó. Vòng kín mới cách $c$ một khoảng nhỏ hơn $\delta$, nên nó nằm trong $\mathcal{C}$. Nó không dài hơn $c$. Vậy $\ell$ hữu hạn, và có các đường trắc địa gấp khúc $c_k \in \mathcal{C}$ có tốc độ không đổi $\ell_k \to \ell$. Theo @lem:hori-near-loops, $\ell \ge \delta > 0$. Ta có thể lấy $\ell_k \le \ell + 1$.

*Một giới hạn.* Theo @prop:pou-compact-embedding, có một phép nhúng $\iota \colon M \to \mathbb{R}^N$. Hàm liên tục $|d\iota(v)|$ có một giá trị lớn nhất $\Lambda$ trên các vectơ đơn vị của $M$ compact. Vậy $|\iota(x) - \iota(y)| \le \Lambda \, d(x, y)$, như độ dài của các đường cong cho thấy. Do đó
$$ |\iota(c_k(s)) - \iota(c_k(t))| \le \Lambda \, d(c_k(s), c_k(t)) \le \Lambda(\ell + 1) |s - t| . $$ {#eq:hori-equicontinuous}
Các ánh xạ $\iota \circ c_k \colon [0, 1] \to \mathbb{R}^N$ đồng liên tục và bị chặn. Theo @thm:fsp-ascoli và @prop:fsp-comparison, một dãy con hội tụ đều. Giới hạn có các giá trị trong tập compact $\iota(M)$. Ánh xạ ngược $\iota(M) \to M$ liên tục đều đối với khoảng cách $d$, vì $\iota(M)$ compact. Vậy có một vòng kín $c$ trong $M$ sao cho $d(c_k(t), c(t)) \to 0$ đều theo $t$.

Theo @lem:hori-near-loops, $c$ đồng luân tự do với $c_k$ khi $k$ lớn, nên $c \in \mathcal{C}$. Theo @lem:hori-semicontinuous, $L(c) \le \ell$, nên $L(c) = \ell$. Giới hạn của $d(c_k(s), c_k(t)) \le \ell_k |s - t|$ là $d(c(s), c(t)) \le \ell |s - t|$.

*Không có chỗ gãy.* Mở rộng $c$ ra $\mathbb{R}$ với chu kỳ $1$. Bất đẳng thức cuối cùng vẫn đúng. Cho $s < t$ với $\ell(t - s) < \frac{\delta}{2}$. Ta khẳng định rằng $d(c(s), c(t)) = \ell(t - s)$. Nếu không, thay $c$ trên $[s, t]$ bằng đường trắc địa ngắn nhất từ $c(s)$ đến $c(t)$, và gọi $c'$ là vòng kín mới, từ $s$ đến $s + 1$. Trên $[s, t]$, cả hai vòng kín đều cách $c(s)$ một khoảng nhỏ hơn $\frac{\delta}{2}$, nên $c'$ đồng luân tự do với $c$. Phần của $c$ trên $[t, s + 1]$ có độ dài không quá $\ell(1 - (t - s))$. Vậy $L(c') < \ell(t - s) + \ell(1 - (t - s)) = \ell$, và điều này mâu thuẫn với cách chọn $\ell$. Khẳng định được chứng minh, và theo @lem:hori-metric-geodesic, $c$ là một đường trắc địa trên $\mathbb{R}$. Nó có chu kỳ $1$ và tốc độ $\ell > 0$. Bước này chỉ dùng việc $c$ có tốc độ không đổi và độ dài $\ell$, nên nó đúng với mỗi vòng kín ngắn nhất của $\mathcal{C}$.
:::

Trong bước cuối, $s$ có thể là thời điểm bất kỳ, nên giới hạn cũng không có chỗ gãy tại điểm gốc.

::: example ex:hori-torus-classes (Các xuyến phẳng)
Một vòng kín trong $\mathbb{R}^2/\mathbb{Z}^2$ nâng được thành một đường cong trong $\mathbb{R}^2$ từ $x$ đến $x + (a, b)$ với $(a, b) \in \mathbb{Z}^2$. Một đồng luân của các vòng kín cũng nâng được, nên $(a, b)$ không thay đổi, và nó xác định lớp. Đường cong có độ dài ít nhất là $\sqrt{a^2 + b^2}$, và dấu bằng xảy ra với đoạn thẳng. Vậy các vòng kín ngắn nhất của lớp $(1, 2)$ là các đoạn thẳng có hướng $(1, 2)$, và độ dài của chúng là $\sqrt5$. Trong @fig:hori-classes có sáu lớp. Qua mỗi điểm đều có một vòng kín như vậy, nên vòng kín ngắn nhất không duy nhất.
:::

::: figure fig:hori-classes {fig=g8-hori-classes width=1.0}
Một vòng kín ngắn nhất cho mỗi lớp trong sáu lớp $(a, b)$ trên xuyến vuông, được vẽ trong hình vuông đơn vị có các cạnh đối được dán với nhau.
:::

::: example ex:hori-cylinder-geodesic (Mặt trụ hyperbolic)
Một vòng kín đi một lần quanh mặt trụ $C_\lambda$ của @ex:hori-hyperbolic-cylinder nâng được thành một đường cong từ $(s, \varphi)$ đến $(s + \log\lambda, \varphi)$. Theo @eq:hori-cylinder, độ dài của nó ít nhất là $\int |ds|/\sin\varphi \ge \log\lambda$. Dấu bằng chỉ xảy ra với $\varphi = \frac{\pi}{2}$. Vậy lớp này có độ dài ngắn nhất $\log\lambda$, và vòng kín ngắn nhất là ảnh của nửa đường thẳng $x = 0$.

Không có đường trắc địa đóng nào khác, sai khác tham số. Gọi $\tilde{\gamma}$ là một nâng của một đường trắc địa đóng lên $\mathbb{H}^2$. Khi đó $\tilde{\gamma}(t + T) = \lambda^k \tilde{\gamma}(t)$ với một $k$ nào đó, và $k \ne 0$, vì $\mathbb{H}^2$ không có đường trắc địa đóng nào. Vậy ảnh của $\tilde{\gamma}$ bất biến dưới $z \mapsto \lambda^k z$. Một nửa đường tròn và một nửa đường thẳng $x = x_0 \ne 0$ thì không bất biến, nên ảnh này là nửa đường thẳng $x = 0$.
:::

Mặt $C_\lambda$ không compact, nhưng vòng kín ngắn nhất vẫn tồn tại. Nói chung thì không phải vậy.

::: example ex:hori-horn (Một lớp không có vòng kín ngắn nhất)
Cho $M = \mathbb{R} \times S^1$ với mêtric $dr^2 + e^{-2r} d\theta^2$. Nó đầy đủ theo @exr:rgeo-cylinder. Đường tròn ở độ cao $r$ có độ dài $2\pi e^{-r}$, và độ dài này tiến đến $0$ khi $r \to \infty$. Mọi đường tròn này nằm trong cùng một lớp, và lớp đó không tầm thường. Vậy infimum của các độ dài là $0$, và không vòng kín nào của lớp có độ dài $0$ (@fig:hori-horn).
:::

::: figure fig:hori-horn {fig=g8-hori-horn width=0.85}
Phần $r \ge 0$ của mặt sừng là mặt tròn xoay trong $\mathbb{R}^3$ có bán kính $e^{-r}$. Các đường tròn tại $r = 0$, $0.5$, $1$, $1.5$ và $2$ nằm trong cùng một lớp. Độ dài của chúng là $6.28$, $3.81$, $2.31$, $1.40$ và $0.85$.
:::

::: check chk:hori-closed
1. Mặt paraboloid $z = x^2 + y^2$ có một tia từ điểm thấp nhất của nó không?
2. Với mặt sừng, bước nào trong chứng minh của @thm:hori-closed-geodesic không còn đúng?
3. Lớp của các vòng kín hằng trên $S^2$ là lớp duy nhất. Định lý nói gì về các đường trắc địa đóng trên $S^2$?
:::
