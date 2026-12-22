---
title: "Hình cầu lồi"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/06-rgeo-convex.md
source_hash: "e22cdde1"
translator: agent
reviewed_by: ""
---

Một tập trong $\mathbb{R}^n$ là lồi nếu nó chứa đoạn thẳng nối mỗi hai điểm của nó. Trên một đa tạp, có thể có nhiều đường trắc địa giữa hai điểm, nên định nghĩa phải nói rõ ta muốn đường nào.

::: definition def:rgeo-convex (Tập lồi mạnh)
Một tập con $U$ của một đa tạp Riemann $M$ là một **tập lồi mạnh** nếu điều sau đúng với mỗi hai điểm $p, q \in U$. Có đúng một đường trắc địa $\gamma \colon [0, 1] \to M$ từ $p$ đến $q$ với $L(\gamma) = d(p, q)$, và $\gamma$ nằm trong $U$.
:::

Đường trắc địa này phải là duy nhất trong toàn bộ $M$, không chỉ trong $U$. Vậy giao của các tập lồi mạnh là một tập lồi mạnh hoặc rỗng: đường trắc địa duy nhất ấy nằm trong mỗi tập.

::: theorem thm:rgeo-convex (Whitehead)
Mỗi $p \in M$ có một bán kính $\rho_0 > 0$ sao cho mọi hình cầu $B_\rho(p)$ với $0 < \rho \le \rho_0$ là lồi mạnh. Hơn nữa, có một $\varepsilon > 0$ sao cho với mỗi $q \in B_{\rho_0}(p)$, hình cầu $B_\varepsilon(q)$ là một hình cầu chuẩn tắc quanh $q$ và chứa $B_{\rho_0}(p)$.
:::

::: proof
*Kế hoạch: dọc theo một đường trắc địa gần $p$, bình phương khoảng cách đến $p$ là một hàm lồi. Vì thế nó lớn nhất ở một trong hai đầu mút.*

Lấy tọa độ chuẩn tắc $x$ tại $p$. Khi đó $f(x) = \frac12 |x|^2 = \frac12 d(p, x)^2$. Dọc theo một đường trắc địa $x(t)$ trong bản đồ này, @eq:rgeo-geodesic cho
$$ (f \circ x)'' = |\dot{x}|^2 + \sum_k x^k \ddot{x}^k = \Big( \delta_{ij} - \sum_k x^k \Gamma^k_{ij}(x) \Big) \dot{x}^i \dot{x}^j . $$ {#eq:rgeo-convex}
Tại $x = 0$, ma trận trong ngoặc là ma trận đơn vị. Vậy có một $r_1 > 0$ sao cho $B_{r_1}(p)$ nằm trong bản đồ và ma trận này xác định dương ở đó. Khi đó $f$ lồi ngặt dọc theo mỗi đường trắc địa không phải là hằng trong $B_{r_1}(p)$.

Lấy $W$ và $\varepsilon$ từ @lem:rgeo-uniformly-normal. Chọn $\rho_0 > 0$ với $B_{\rho_0}(p) \subseteq W$, $2\rho_0 \le \varepsilon$ và $3\rho_0 \le r_1$. Khẳng định cuối của định lý đúng do cách chọn $W$.

Cho $0 < \rho \le \rho_0$ và $q, q' \in B_\rho(p)$. Khi đó $q'$ nằm trong hình cầu chuẩn tắc $B_\varepsilon(q)$. Theo @thm:rgeo-locally-shortest, có đúng một đường trắc địa ngắn nhất $\gamma \colon [0, 1] \to M$ từ $q$ đến $q'$. Độ dài của nó là $d(q, q') < 2\rho$, nên mỗi điểm của nó cách $p$ một khoảng nhỏ hơn $\rho + 2\rho \le r_1$. Do đó $f \circ \gamma$ lồi trên $[0, 1]$, và nó không vượt quá số lớn hơn trong hai giá trị tại hai đầu mút. Các giá trị này nhỏ hơn $\frac12 \rho^2$. Vậy $\gamma$ nằm trong $B_\rho(p)$.
:::

::: example ex:rgeo-sphere-convex (Các hình cầu của mặt cầu)
Hình cầu mở $B_\rho(p) = \{x \in S^2 : \langle p, x \rangle > \cos \rho\}$ với $0 < \rho \le \pi$ là lồi mạnh khi và chỉ khi $\rho \le \frac{\pi}{2}$.

Cho $\rho \le \frac{\pi}{2}$ và $x, y \in B_\rho(p)$. Cả hai nằm trong một nửa mặt cầu mở, nên $y \ne -x$, và có đúng một đường trắc địa ngắn nhất. Các điểm của nó là $z = \alpha x + \beta y$ với $\alpha, \beta \ge 0$ và $|z| = 1$. Vậy $\alpha + \beta \ge |z| = 1$, và
$$ \langle p, z \rangle > (\alpha + \beta) \cos \rho \ge \cos \rho . $$
Cho $\rho > \frac{\pi}{2}$. Khi đó hình cầu chứa đường tròn lớn $\langle p, x \rangle = 0$. Đường tròn này có các điểm đối tâm, và có vô số đường trắc địa ngắn nhất nối chúng. Vậy hình cầu không lồi mạnh. @fig:rgeo-convex cho thấy hai điểm khác mà đường trắc địa ngắn nhất giữa chúng rời khỏi hình cầu.
:::

::: figure fig:rgeo-convex {fig=g8-rgeo-convex width=1.0}
Hai hình cầu tâm $p$ trên mặt cầu đơn vị. (a) Bán kính là $60^\circ$. Đường trắc địa ngắn nhất giữa hai điểm của hình cầu luôn nằm trong hình cầu. (b) Bán kính là $120^\circ$, và mặt cầu được nhìn từ phía đối diện với $p$. Hai điểm cách $p$ một góc $105^\circ$. Đường trắc địa ngắn nhất giữa chúng rời khỏi hình cầu. Đường cong nét đứt trong hình cầu dài hơn.
:::

## Tập hình sao và phủ tốt

Một tập mở $\Omega \subseteq \mathbb{R}^n$ là hình sao đối với $0$ nếu $x \in \Omega$ kéo theo $tx \in \Omega$ với $0 \le t \le 1$. Khoảng cách từ $0$ đến biên của nó, xét như một hàm của hướng, không nhất thiết liên tục. Vì thế bạn không thể kéo giãn mỗi tia bằng một công thức theo khoảng cách này. Thay vào đó, chứng minh tiếp theo dùng một hàm bằng không ở ngoài $\Omega$.

::: lemma lem:rgeo-star-shaped (Tập hình sao)
Mỗi tập mở $\Omega \subseteq \mathbb{R}^n$ là hình sao đối với $0$ và chứa $0$ thì vi phôi với $\mathbb{R}^n$.
:::

::: proof
Theo @prop:pou-zero-set, có một hàm trơn $\varphi \colon \mathbb{R}^n \to [0, \infty)$ sao cho tập các điểm có $\varphi > 0$ đúng bằng $\Omega$. Thay nó bằng $\varphi/(1 + \varphi)$, để có $\varphi < 1$. Định nghĩa
$$ h \colon \Omega \to \mathbb{R}^n , \qquad h(x) = \lambda(x) \, x , \qquad \lambda(x) = \int_0^1 \frac{dt}{\varphi(tx)} . $$ {#eq:rgeo-star}
Đoạn thẳng từ $0$ đến $x$ là một tập con compact của $\Omega$, nên tích phân hữu hạn, và $\lambda$ trơn và dương. Ta chứng minh rằng $h$ là một vi phôi.

*Dọc theo một tia.* Cho $|u| = 1$. Tập các $s \ge 0$ với $su \in \Omega$ là một khoảng $[0, R)$ với $0 < R \le \infty$. Với $s < R$, phép đổi biến $\tau = st$ cho
$$ h(su) = H(s) \, u , \qquad H(s) = \int_0^s \frac{d\tau}{\varphi(\tau u)} . $$
Vậy $H(0) = 0$ và $H'(s) = 1/\varphi(su) > 0$. Ta khẳng định rằng $H(s) \to \infty$ khi $s \to R$. Nếu $R = \infty$, điều này đúng vì $1/\varphi > 1$. Nếu $R < \infty$, thì $Ru \notin \Omega$, nên $\varphi(Ru) = 0$. Hàm $\varphi$ trơn, nên $\varphi(\tau u) \le C(R - \tau)$ trên $[0, R]$ với một hằng số $C$ nào đó. Tích phân của $1/(C(R - \tau))$ đến $R$ là vô hạn. Do đó $H$ là một song ánh từ $[0, R)$ lên $[0, \infty)$. Vì $h$ biến mỗi tia thành chính nó, $h$ là một song ánh từ $\Omega$ lên $\mathbb{R}^n$.

*Đạo hàm.* Tại $0$ ta có $dh_0 = \lambda(0) \cdot 1$, và ánh xạ này khả nghịch. Cho $x = su$ với $s > 0$, và cho $dh_x(w) = \lambda(x) w + d\lambda_x(w) \, x = 0$. Khi đó $w$ là một bội của $u$. Nhưng $dh_x(u) = H'(s) u \ne 0$, nên $w = 0$. Vậy $dh_x$ khả nghịch ở mọi nơi, và theo định lý hàm ngược, ánh xạ ngược của $h$ trơn.
:::

::: corollary cor:rgeo-good-cover (Phủ tốt tồn tại)
Cho $M$ là một đa tạp với một mêtric Riemann. Mỗi phủ mở của $M$ có một phủ mịn hơn gồm các hình cầu $B_\rho(p)$ với $\rho \le \rho_0$ như trong @thm:rgeo-convex. Mỗi phủ mịn hơn như vậy là một phủ tốt: giao của hữu hạn tập của nó là rỗng hoặc vi phôi với $\mathbb{R}^n$.
:::

::: proof
Với mỗi $p \in M$, lấy một hình cầu $B_\rho(p)$ với $\rho \le \rho_0$ nằm trong một tập của phủ đã cho. Các hình cầu này là một phủ mịn hơn. Cho $V$ là một giao khác rỗng của hữu hạn hình cầu trong số này, cho $B$ là một trong các hình cầu đó, và cho $q \in V$. Tập $V$ mở và lồi mạnh.

Theo phần cuối của @thm:rgeo-convex, có một hình cầu chuẩn tắc $\exp_q(B_\varepsilon(0))$ chứa $B$, nên nó chứa $V$. Gọi $\Omega \subseteq B_\varepsilon(0) \subset T_qM$ là tập mở với $\exp_q(\Omega) = V$. Nếu $v \in \Omega$, thì $t \mapsto \exp_q(tv)$, $0 \le t \le 1$, là đường trắc địa ngắn nhất duy nhất từ $q$ đến $\exp_q v$. Nó nằm trong $V$, nên $tv \in \Omega$. Do đó $\Omega$ là hình sao đối với $0$. Theo @lem:rgeo-star-shaped, $V$ vi phôi với $\Omega$ và với $\mathbb{R}^n$.
:::

Mỗi đa tạp có một mêtric Riemann, nên mỗi đa tạp có một phủ tốt. G4 đã dùng điều này cho định lý de Rham (@def:drc-good-cover). Một đa tạp compact có một phủ tốt hữu hạn.

::: check chk:rgeo-convex
1. Những khoảng mở nào của đường tròn có độ dài $2\pi$ là lồi mạnh?
2. Một hình cầu mở bán kính $\frac14$ trong xuyến vuông $\mathbb{R}^2/\mathbb{Z}^2$ có lồi mạnh không?
3. Tính $h$ trong @eq:rgeo-star với $\Omega = (-1, 1)$ và $\varphi(x) = 1 - x^2$ trên $\Omega$.
:::
