---
title: "Trị riêng thứ nhất"
source: content/G8-riemannian-geometry/12-bochner-method/06-boch-eigenvalue.md
source_hash: "b1ed86bc"
translator: agent
reviewed_by: ""
---

Phương pháp này cũng dùng được cho các hàm: ta lấy tích phân của @eq:boch-functions với một hàm riêng. Số $\lambda$ là một *trị riêng* của $-\Delta$ trên một đa tạp compact liên thông $M$ nếu có một hàm trơn $f \ne 0$ với $-\Delta f = \lambda f$. Theo @prop:boch-adjoint, ta có
$$ \lambda \int_M f^2 \, dV_g = (\delta \, df, f) = \int_M |\nabla f|^2 \, dV_g . $$ {#eq:boch-rayleigh}
Vậy $\lambda \ge 0$, và $\lambda = 0$ chỉ đúng với các hàm hằng. Trị riêng dương nhỏ nhất là $\lambda_1$. Nó tồn tại trên mỗi đa tạp compact $M$, nhưng ta không chứng minh điều này. Trong mỗi ví dụ dưới đây, ta tìm ra nó.

## Ước lượng

::: theorem thm:boch-lichnerowicz (Lichnerowicz)
Cho $M$ là một đa tạp Riemann compact liên thông có số chiều $n \ge 2$ với $\operatorname{Ric} \ge (n-1)k \, g$, trong đó $k > 0$ là một số. Khi đó mỗi trị riêng $\lambda > 0$ của $-\Delta$ thỏa mãn $\lambda \ge nk$. Nếu $\lambda = nk$, thì mỗi hàm riêng $f$ của $\lambda$ thỏa mãn $\operatorname{Hess} f = -k f \, g$.
:::

Đây là **ước lượng Lichnerowicz**.

::: proof
Gọi $h_1, \dots, h_n$ là các trị riêng của dạng đối xứng $\operatorname{Hess} f$ tại một điểm. Khi đó $(\Delta f)^2 = (h_1 + \dots + h_n)^2 \le n(h_1^2 + \dots + h_n^2)$, tức là
$$ |\operatorname{Hess} f|^2 \ge \tfrac1n (\Delta f)^2 = \tfrac{\lambda^2}{n} f^2 , $$ {#eq:boch-trace}
với đẳng thức chỉ khi $\operatorname{Hess} f = \frac1n \Delta f \, g$. Lấy tích phân của @eq:boch-functions với $\Delta f = -\lambda f$, rồi dùng @eq:boch-trace, @eq:boch-rayleigh và cận của $\operatorname{Ric}$:
$$ 0 \ge \Big( \frac{\lambda}{n} - \lambda + (n-1)k \Big) \int_M |\nabla f|^2 \, dV_g = (n-1) \Big( k - \frac{\lambda}{n} \Big) \int_M |\nabla f|^2 \, dV_g . $$ {#eq:boch-lichnerowicz}
Vì $\lambda > 0$, nên $f$ không phải là hằng và tích phân cuối là dương. Do đó $\lambda \ge nk$. Nếu $\lambda = nk$, thì đẳng thức trong @eq:boch-trace xảy ra tại mỗi điểm, và $\frac1n \Delta f = -kf$.
:::

Trên mặt cầu đơn vị $S^n$, độ cao $z$ thỏa mãn $\operatorname{Hess} z = -z g$. Vậy $-\Delta z = nz$, và với $k = 1$, cận này đạt được. Có đa tạp nào khác với đẳng thức không?

## Đẳng thức

::: theorem thm:boch-obata (Obata)
Cho $M$ là một đa tạp Riemann đầy đủ liên thông có số chiều $n \ge 2$, và $k > 0$. Giả sử một hàm $f$ trên $M$, không phải là hằng, thỏa mãn
$$ \operatorname{Hess} f = -k f \, g . $$ {#eq:boch-obata}
Khi đó $M$ đẳng cự với mặt cầu $S^n(1/\sqrt{k})$. Vậy đẳng thức trong @thm:boch-lichnerowicz chỉ xảy ra với mặt cầu này.
:::

Đây là **định lý Obata**. Kế hoạch của chứng minh như sau. Dọc theo các đường trắc địa, $f$ là một hàm côsin. Vậy các đường trắc địa xuất phát từ một điểm $p$ mà tại đó $f$ đạt giá trị lớn nhất tách ra xa nhau như trên mặt cầu. Chúng đều gặp lại nhau ở khoảng cách $\rho = \pi/\sqrt{k}$ (@fig:boch-obata). Điều này cho một phép đẳng cự, trước hết ở ngoài điểm cuối, rồi khắp nơi.

::: proof
*1. Một giá trị lớn nhất.* Cho $\gamma$ là một đường trắc địa có tốc độ đơn vị và $u = f \circ \gamma$. Theo @eq:boch-obata, $u'' = -ku$. Vậy $u$ là một tổ hợp của $\cos \sqrt{k} t$ và $\sin \sqrt{k} t$. Xuất phát từ một điểm $x$ với $\nabla f(x) \ne 0$ theo hướng của $\nabla f$. Khi đó $u(t) = a \cos \sqrt{k}(t - t_0)$ với $a^2 = f(x)^2 + \frac1k |\nabla f(x)|^2$, $a > 0$ và $0 < t_0 < \rho$. Đặt $p = \gamma(t_0)$, nên $f(p) = a$. Hàm $|\nabla f|^2 + kf^2$ có đạo hàm $2 \operatorname{Hess} f(\nabla f, Y) + 2kf \, Yf = 0$ theo mỗi hướng $Y$. Vậy nó là hằng số $ka^2$, và $\nabla f(p) = 0$. Chia $f$ cho $a$. Khi đó $f(p) = 1$ và
$$ |\nabla f|^2 = k(1 - f^2) , \qquad f(\exp_p(t\xi)) = \cos \sqrt{k} t \qquad (|\xi| = 1) . $$ {#eq:boch-cosine}
Cho $\gamma(t) = \exp_p(t\xi)$ và $0 < t < \rho$. Khi đó $\langle \nabla f, \gamma' \rangle = -\sqrt{k} \sin \sqrt{k} t$, và $|\nabla f|$ là giá trị tuyệt đối của số này. Vậy
$$ \nabla f = -\sqrt{k} \, \sin(\sqrt{k} t) \, \gamma'(t) . $$ {#eq:boch-gradient}

*2. Hình cầu bán kính $\rho$.* Ánh xạ $\exp_p$ là đơn ánh trên $B_\rho(0) \subset T_pM$. Với $q = \exp_p(t\xi)$ và $0 \le t < \rho$, giá trị $f(q)$ cho $t$, và khi $t > 0$, vectơ $\nabla f(q)$ cho $\gamma'(t)$ và do đó cho $\xi$. Bây giờ, cho $\xi_s$ là một đường cong gồm các vectơ đơn vị với $\xi_0 = \xi$ và đạo hàm $w \perp \xi$ tại $s = 0$. Trường Jacobi của họ $\exp_p(t\xi_s)$ có $J(0) = 0$ và $J'(0) = w$. Lấy đạo hàm @eq:boch-gradient theo $s$. Ở vế trái ta được $\nabla_J \nabla f = -kfJ$, và ở vế phải $\gamma'$ trở thành $J'$ theo tính đối xứng @eq:lcc-symmetry. Vậy với $0 < t < \rho$, ta có
$$ J' = \sqrt{k} \cot(\sqrt{k} t) \, J , \qquad J(t) = \mathrm{sn}_k(t) \, E(t) , $$ {#eq:boch-jacobi}
trong đó $\mathrm{sn}_k(t) = \frac{1}{\sqrt{k}} \sin \sqrt{k} t$ và $E$ là trường song song với $E(0) = w$. Theo @prop:jac-dexp và @thm:rgeo-gauss-lemma, $d\exp_p$ là song ánh tại $t\xi$, và trong các tọa độ $(r, \xi)$, mêtric là $dr^2 + \mathrm{sn}_k(r)^2 \, ds^2$. Vậy $\exp_p$ là một vi phôi từ $B_\rho(0)$ lên một tập mở $U$.

*3. Thêm một điểm.* Theo @eq:boch-jacobi, $J(\rho) = 0$. Vậy ánh xạ $\xi \mapsto \exp_p(\rho\xi)$ có đạo hàm bằng $0$. Mặt cầu đơn vị của $T_pM$ liên thông, vì $n \ge 2$, nên ánh xạ này là hằng. Gọi $q$ là giá trị của nó. Khi đó $f(q) = -1$ và $q \notin U$. Ta chứng minh rằng $M = U \cup \{q\}$. Với $x \in M$, cho $\gamma(t) = \exp_p(t\xi)$, $0 \le t \le \ell$, là một đường trắc địa ngắn nhất từ $p$ đến $x$ (@thm:hori-hopf-rinow). Nếu $\ell > \rho$, thì nó đi qua $q$. Thay phần của nó trước $q$ bằng $\exp_p(t\xi')$ với $\xi' \ne \xi$. Đường cong mới có cùng độ dài và có một chỗ gãy tại $q$. Theo @cor:rgeo-shortest-is-geodesic, nó không phải là đường cong ngắn nhất, mâu thuẫn. Vậy $\ell \le \rho$, và $x \in U$ hoặc $x = q$.

*4. Mặt cầu.* Cho $\bar{p} \in S = S^n(1/\sqrt{k})$, và cho $I \colon T_pM \to T_{\bar{p}}S$ là một phép đẳng cự tuyến tính. Trên $S$, bước 2 đúng với hàm $\sqrt{k} \, z$, với $\bar{p}$ là cực bắc. Vậy $\Phi = \exp_{\bar{p}} \circ \, I \circ \exp_p^{-1}$ là một phép đẳng cự từ $U$ lên $S$ bỏ đi điểm $-\bar{p}$. Đặt $\Phi(q) = -\bar{p}$. Các điểm $\exp_p(r\xi)$ và $\exp_{\bar{p}}(rI\xi)$ lần lượt cách $q$ và $-\bar{p}$ không quá $\rho - r$. Theo @eq:boch-cosine, $r \to \rho$ nếu một điểm tiến đến $q$, vì $f \to -1$. Vậy $\Phi$ và $\Phi^{-1}$ liên tục. Một đường trắc địa ngắn nhất $c$ của $M$ từ $x$ đến $y$ gặp $q$ không quá một lần. Một hoặc hai phần của $\Phi \circ c$ có cùng độ dài với các phần của $c$. Vậy $d_S(\Phi(x), \Phi(y)) \le d(x, y)$, và điều tương tự đúng với $\Phi^{-1}$. Do đó $\Phi$ bảo toàn khoảng cách, và theo @thm:hori-myers-steenrod nó là một phép đẳng cự.

Nếu đẳng thức xảy ra trong @thm:boch-lichnerowicz, thì một hàm riêng thỏa mãn @eq:boch-obata, và một đa tạp compact $M$ là đầy đủ.
:::

::: figure fig:boch-obata {fig=g8-boch-obata width=0.95}
(a) Hàm $f = z$ trên mặt cầu đơn vị có $\operatorname{Hess} f = -f g$. Các đường mức được vẽ ở các khoảng cách $\frac{\pi}{8}, \frac{2\pi}{8}, \dots, \frac{7\pi}{8}$ từ $p$. Các đường trắc địa xuất phát từ $p$ trực giao với chúng và gặp lại nhau tại $q$. (b) Dọc theo mỗi đường trắc địa này, $f = \cos t$, và trường $J$ có độ dài $\sin t$.
:::

Vì sao $\mathbb{R}P^n$ với $K = k$ bị loại trừ? Ở đó, một đường trắc địa từ $p$ trở lại $p$ sau độ dài $\rho$. Vậy $f(p)$ sẽ vừa bằng $1$ vừa bằng $-1$.

## Năm không gian

Để biết $\lambda_1$, ta phải chắc chắn rằng ta đã tìm ra mọi trị riêng.

::: lemma lem:boch-spectrum (Một danh sách đầy đủ)
Cho $M$ compact, và cho $V_1, V_2, \dots$ là các không gian tuyến tính gồm các hàm trơn với $-\Delta f = \mu_j f$ khi $f \in V_j$. Giả sử các tổng hữu hạn của các hàm thuộc các $V_j$ trù mật trong $C(M)$ theo chuẩn đều. Khi đó mỗi trị riêng của $-\Delta$ là một trong các số $\mu_j$.
:::

::: proof
Giả sử $-\Delta f = \lambda f$, trong đó $\lambda \ne \mu_j$ với mọi $j$. Với $h \in V_j$, ta có $\lambda(f, h) = (\delta \, df, h) = (f, \delta \, dh) = \mu_j(f, h)$, nên $(f, h) = 0$. Do đó $(f, h) = 0$ với mọi $h \in C(M)$. Với $h = f$, điều này cho $f = 0$.
:::

::: example ex:boch-sphere-spectrum (Các trị riêng của $S^n$)
Cho $P$ là một đa thức thuần nhất bậc $l$ trên $\mathbb{R}^{n+1}$ với $\sum \partial_i^2 P = 0$. Với một vectơ đơn vị $v \perp x$, đạo hàm cấp hai của $P(\cos t \, x + \sin t \, v)$ tại $t = 0$ là $\operatorname{Hess} P(v, v) - lP(x)$. Đạo hàm cấp hai của $P$ theo hướng $x$ là $l(l-1)P(x)$. Lấy tổng trên một cơ sở trực chuẩn của $T_xS^n$:
$$ \Delta P = -l(l-1)P - nlP = -l(l+n-1)P \qquad \text{trên } S^n . $$ {#eq:boch-sphere-spectrum}
Các hàm này là đủ. Trên các đa thức thuần nhất bậc $d$, gọi $\langle P, Q \rangle$ là số nhận được khi toán tử $P(\partial_0, \dots, \partial_n)$ tác động lên $Q$. Các đơn thức khác nhau trực giao với nhau, và $\langle P, P \rangle > 0$ với $P \ne 0$. Ta có $\langle |x|^2 P, Q \rangle = \langle P, \sum \partial_i^2 Q \rangle$. Vậy mỗi $Q$ là tổng của một đa thức điều hòa và $|x|^2 P$ với $P$ có bậc $d - 2$. Trên $S^n$, ta có $|x|^2 = 1$, và bằng quy nạp, mỗi đa thức ở đó là một tổng các đa thức điều hòa. Các đa thức trù mật trong $C(S^n)$ theo @thm:sw-stone-weierstrass. Với mỗi $l$, phần thực của $(x_0 + ix_1)^l$ là điều hòa và khác $0$. Vậy theo @lem:boch-spectrum, các trị riêng là $l(l+n-1)$, $l = 0, 1, 2, \dots$, và $\lambda_1 = n$.
:::

::: example ex:boch-five (Năm không gian)
Trong mỗi trường hợp, $nk$ là cận của @thm:boch-lichnerowicz với $k$ tốt nhất (@fig:boch-ratio).

- Mặt cầu $S^2$ có $\lambda_1 = 2$ và $nk = 2$.
- Các hàm trên $\mathbb{R}P^n$ là các hàm chẵn trên $S^n$. Trung bình của $P(x)$ và $P(-x)$ bằng $0$ với $l$ lẻ, nên chỉ còn lại đúng các $l$ chẵn, và $\lambda_1 = 2(n+1)$. Với $\mathbb{R}P^2$, số này là $6$ so với cận $2$. Với $\mathbb{R}P^3$, nó là $8$ so với cận $3$.
- Trên $S^2 \times S^2$, các tổng của các tích $P(x)Q(y)$ trù mật. Các trị riêng là $l(l+1) + m(m+1)$, nên $\lambda_1 = 2$. Ở đây $\operatorname{Ric} = g$, $k = \frac13$ và $nk = \frac43$.
- Không gian $\mathbb{C}P^2$ với $1 \le K \le 4$ có $\operatorname{Ric} = 6g$ (@cor:rcur-cpn), $k = 2$ và $nk = 8$. Cho $\pi \colon S^{2n+1} \to \mathbb{C}P^n$ là phép ngập của @def:rmet-fubini-study. Theo phần 2 của @lem:rcur-lifts, $\operatorname{Hess}(f \circ \pi)(\bar{X}, \bar{X}) = \operatorname{Hess} f(X, X) \circ \pi$. Các thớ là các đường tròn lớn, và trên mỗi thớ, đạo hàm cấp hai của $f \circ \pi$ bằng $0$. Do đó $\Delta(f \circ \pi) = (\Delta f) \circ \pi$. Phép lấy trung bình theo tác động của đường tròn biến một đa thức điều hòa bậc $l$ thành một đa thức bất biến điều hòa cùng bậc. Trung bình này bằng $0$ với $l$ lẻ, vì $-1$ tác động. Với $l = 2j$ và số chiều $2n + 1$, các trị riêng là $2j(2j + 2n) = 4j(j + n)$. Với $j = 1$ có hàm $|z_0|^2 - |z_1|^2$. Vậy $\lambda_1 = 4(n+1)$, tức là $12$ với $n = 2$.
:::

::: figure fig:boch-ratio {fig=g8-boch-ratio width=0.85}
Trị riêng thứ nhất $\lambda_1$ (các chấm đặc) và cận $nk$ (các vòng tròn rỗng) của năm không gian. Chúng chỉ trùng nhau với mặt cầu tròn.
:::

::: check chk:boch-eigenvalue
1. Chứng minh của @thm:boch-lichnerowicz dùng $n \ge 2$ ở đâu? Điều gì xảy ra trên một đường tròn?
2. Cho $M = S^1(R) \times S^2$, trong đó đường tròn có bán kính $R$. Tìm $\lambda_1$. Vì sao không có một cận dưới dương chung cho mọi $R$?
3. Những hàm nào trên $S^n$ thỏa mãn $\operatorname{Hess} f = -f g$?
:::
