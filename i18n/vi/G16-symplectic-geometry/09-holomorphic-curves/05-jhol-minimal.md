---
title: "Diện tích nhỏ nhất và tính đơn điệu"
source: content/G16-symplectic-geometry/09-holomorphic-curves/05-jhol-minimal.md
source_hash: "59892d49"
translator: agent
reviewed_by: ""
---

Bây giờ ta giữ lời hứa của @sec:jhol-opening. Chứng minh có hai phần. Định lý Stokes nói rằng các mặt thuộc cùng một lớp có cùng tích phân của $\omega$. Một bất đẳng thức trong một không gian tiếp xúc nói rằng tích phân này nhiều nhất bằng diện tích.

## Bất đẳng thức Wirtinger

Cho $J$ tương thích với $\omega$ trên một không gian vectơ $V$, và đo các độ dài bằng $g_J$. Diện tích của hình bình hành dựng trên hai vectơ là
$$ |v \wedge w| = \sqrt{|v|^2\,|w|^2 - g_J(v, w)^2} . $$ {#eq:jhol-area}

::: lemma lem:jhol-wirtinger (Bất đẳng thức Wirtinger cho hai vectơ) {lean="none: planned for the Lean file of this chapter"}
Với mọi $v, w \in V$ ta có $|\omega(v, w)| \le |v \wedge w|$. Dấu bằng xảy ra khi và chỉ khi $v$ và $w$ phụ thuộc tuyến tính, hoặc không gian sinh bởi chúng là một đường thẳng phức, tức là một mặt phẳng $L$ với $JL = L$.
:::

::: proof
Với các vectơ phụ thuộc, cả hai vế bằng $0$. Cho $v$ và $w$ độc lập, và cho $w' = w - cv$ trực giao với $v$. Khi đó $|v \wedge w| = |v|\,|w'|$ và $\omega(v, w) = \omega(v, w')$. Vì $\omega(v, w') = \omega(Jv, Jw') = g_J(Jv, w')$, bất đẳng thức Cauchy-Schwarz cho
$$ |\omega(v, w)| = |g_J(Jv, w')| \le |Jv|\,|w'| = |v|\,|w'| . $$
Dấu bằng xảy ra khi và chỉ khi $w'$ là một bội của $Jv$. Khi đó không gian sinh bởi $v$ và $w$ là không gian sinh bởi $v$ và $Jv$, một đường thẳng phức. Ngược lại, nếu không gian sinh là một đường thẳng phức thì nó chứa $Jv$. Vectơ này trực giao với $v$, và $w'$ cũng vậy. Trong một mặt phẳng, chúng là bội của nhau.
:::

Nếu $v$ và $w$ là các vectơ đơn vị trực giao thì $\omega(v, w) = \cos\vartheta$, trong đó $\vartheta$ là góc giữa $Jv$ và $w$. @fig:jhol-wirtinger cho thấy điều này. Giá trị là $1$ với một đường thẳng phức có hướng $(v, Jv)$, là $-1$ với hướng ngược lại, và là $0$ nếu mặt phẳng đẳng hướng.

::: figure fig:jhol-wirtinger {fig=g16-jhol-wirtinger width=0.95}
(a) Các vectơ đơn vị $w$ trực giao với $v$, với ba góc $\vartheta$ giữa $Jv$ và $w$. Vectơ $v$ hướng ra khỏi trang giấy. (b) Giá trị của $\omega$ trên hình vuông đơn vị có các cạnh $v$ và $w$, như một hàm của $\vartheta$. Các chấm ứng với các vectơ trong (a).
:::

## Diện tích nhỏ nhất

Diện tích của một ánh xạ trơn $v \colon \Sigma \to M$ của một mặt compact định hướng là $\operatorname{area}(v) = \int_\Sigma |v_s \wedge v_t| \, ds \, dt$, trong các bản đồ dương. Các phần được phủ nhiều lần thì được tính nhiều lần. Nếu $v$ là $J$-chỉnh hình thì $|v_s \wedge v_t| = |v_s|^2$, và diện tích là năng lượng.

Ta nói rằng $v \colon \Sigma' \to M$ là một *ánh xạ so sánh* (competitor) của $u \colon \Sigma \to M$ nếu hai điều kiện sau đúng. Có một vi phôi $\varphi \colon \partial\Sigma \to \partial\Sigma'$ giữ hướng của biên, với $v \circ \varphi = u$ trên $\partial\Sigma$. Và $\int_{\Sigma'} v^*\theta = \int_\Sigma u^*\theta$ với mỗi 2-dạng đóng $\theta$ trên $M$. Với các mặt đóng, chỉ còn lại điều kiện thứ hai, và nó nói rằng $[u] = [v]$. Trong $\mathbb{R}^{2n}$, điều kiện thứ hai suy ra từ điều kiện thứ nhất: mỗi dạng đóng $\theta$ là $d\beta$ (@thm:drc-poincare-lemma), và cả hai tích phân đều là tích phân của $\beta$ trên biên.

::: theorem thm:jhol-minimal (Các đường cong chỉnh hình có diện tích nhỏ nhất) {lean="none: Mathlib has no symplectic manifolds and no integration of forms on them"}
Cho $J$ tương thích với $\omega$, và cho $u \colon \Sigma \to M$ là một đường cong $J$-chỉnh hình trên một mặt Riemann compact có biên hoặc không có biên. Khi đó
$$ \operatorname{area}(u) = \int_\Sigma u^*\omega \le \operatorname{area}(v) $$ {#eq:jhol-least-area}
với mỗi ánh xạ so sánh $v \colon \Sigma' \to M$. Dấu bằng xảy ra khi và chỉ khi tại mỗi điểm nơi $v_s$ và $v_t$ độc lập, chúng sinh ra một đường thẳng phức và $\omega(v_s, v_t) > 0$.
:::

::: proof
Đẳng thức đầu là @prop:jhol-energy, vì diện tích và năng lượng của $u$ bằng nhau. Theo điều kiện thứ hai, $\int_\Sigma u^*\omega = \int_{\Sigma'} v^*\omega$. Theo @lem:jhol-wirtinger
$$ \int_{\Sigma'} v^*\omega = \int_{\Sigma'} \omega(v_s, v_t) \, ds \, dt \le \int_{\Sigma'} |v_s \wedge v_t| \, ds \, dt = \operatorname{area}(v) . $$
Cả hai hàm dưới dấu tích phân đều liên tục. Vậy dấu bằng xảy ra khi và chỉ khi chúng bằng nhau tại mỗi điểm. Đây là trường hợp dấu bằng trong bổ đề, cùng với $\omega(v_s, v_t) \ge 0$.
:::

Vậy mặt $w = z^2$ trên đĩa đơn vị có diện tích nhỏ nhất, $3\pi$, trong số mọi mặt compact định hướng trong $\mathbb{R}^4$ có cùng đường cong biên với nó. Các mặt đó có thể có lỗ và quai, và chúng có thể ở xa. Trong một đa tạp Kähler đóng, mỗi đường cong phức đóng có diện tích nhỏ nhất trong lớp của nó.

## Tính đơn điệu

Định lý tiếp theo nói về các mảnh nhỏ của một đường cong. Cho một đường cong đi qua tâm của một hình cầu và có biên, nếu có, nằm ngoài hình cầu. Định lý nói rằng một đĩa phẳng là điều tốt nhất mà nó có thể đạt được.

Một ánh xạ $u \colon \Sigma \to B$ là *riêng* nếu nghịch ảnh của mỗi tập compact là compact. Với hình cầu mở $B = B^{2n}(r)$, điều này có nghĩa là $u(\zeta)$ tới gần biên của hình cầu khi $\zeta$ rời khỏi mọi tập con compact của $\Sigma$.

::: theorem thm:jhol-monotonicity (Tính đơn điệu) {lean="none: Mathlib has no integration of forms on surfaces"}
Cho $\Sigma$ là một mặt Riemann liên thông không có biên. Cho $u \colon \Sigma \to B^{2n}(r)$ là một ánh xạ $J_0$-chỉnh hình riêng, không là hằng, với $0$ nằm trong ảnh của nó. Với $0 < s < r$, cho $a(s) = \int_{\{|u| < s\}} u^*\omega_0$. Khi đó $a(s)$ hữu hạn, thương $a(s)/s^2$ không giảm khi $s$ tăng, và giới hạn của nó khi $s \to 0$ ít nhất là $\pi$. Vậy
$$ a(s) \ge \pi s^2 \quad \text{với } 0 < s < r , \qquad \int_\Sigma u^*\omega_0 \ge \pi r^2 . $$ {#eq:jhol-monotonicity}
:::

::: proof
Tập $\{|u| \le s\}$ compact, nên $a(s)$ hữu hạn. Như trong chứng minh của @cor:jhol-constant, $u^*\omega_0 \ge 0$, nên $a$ không giảm. Tập $\{|u| < s\}$ là mở và khác rỗng, và $u$ không là hằng trên bất kỳ tập mở nào, theo các nhận xét sau @lem:jhol-power-series. Vậy $a(s) > 0$.

*Biên.* Cho $\rho = |u|$, một hàm trơn ở những nơi $u \ne 0$. Gọi $s \in (0, r)$ là chính quy nếu $d\rho \ne 0$ trên $\{\rho = s\}$. Theo định lý Sard (@thm:pou-sard), tập các giá trị không chính quy có độ đo không. Tập $O$ các giá trị chính quy là mở, vì $u$ là ánh xạ riêng. Với $s \in O$, tập $\{\rho \le s\}$ là một mặt compact có biên $\{\rho = s\}$. Cho $\ell(s)$ là độ dài của $u$ trên biên này. Với $\alpha_z(v) = \frac12\langle iz, v\rangle$ ta có $d\alpha = \omega_0$ và $|\alpha_z(v)| \le \frac12|z|\,|v|$. Vậy định lý Stokes cho
$$ a(s) = \int_{\{\rho = s\}} u^*\alpha \le \frac12\,s\,\ell(s) . $$ {#eq:jhol-isoperimetric}

*Sự tăng.* Trên $\{\rho \in O\}$ ta có $du \ne 0$, nên các độ dài của các vectơ $du(v)$ cho một mêtric Riemann ở đó, và $u^*\omega_0$ là dạng diện tích của nó. Hàm $\rho$ là hợp thành của $u$ với hàm khoảng cách đến $0$, nên $|\nabla\rho| \le 1$. Cho $s_1 < s_2$ nằm trong một khoảng của $O$. Dòng của $\nabla\rho/|\nabla\rho|^2$ nâng $\rho$ lên với tốc độ $1$. Nó cho các tọa độ trên $\{s_1 < \rho < s_2\}$, đó là $\rho$ và một tham số trên đường cong $\{\rho = s_1\}$. Trong các tọa độ này, phần tử diện tích là $|\nabla\rho|^{-1} \, d\rho$ nhân với phần tử độ dài của đường cong $\{\rho = s\}$. Vậy $a$ trơn trên $O$, và
$$ a'(s) = \int_{\{\rho = s\}} \frac{d\ell}{|\nabla\rho|} \ge \ell(s) \ge \frac{2a(s)}{s} . $$ {#eq:jhol-growth}
Do đó $(\log a)' \ge 2/s$ trên $O$.

*So sánh.* Cho $0 < s < t < r$. Tập $O \cap (s, t)$ là hợp của các khoảng mở rời nhau, và phần bù của nó trong $(s, t)$ có độ đo không. Hàm $\log a$ không giảm, nên độ tăng của nó từ $s$ đến $t$ ít nhất bằng tổng các độ tăng của nó trên các khoảng này. Vì vậy
$$ \log a(t) - \log a(s) \ge \int_{O \cap (s, t)} \frac{2}{x} \, dx = 2\log\frac ts , $$
và $a(t)/t^2 \ge a(s)/s^2$.

*Giới hạn tại $0$.* Cho $u(p) = 0$, và lấy một bản đồ phức $\zeta$ với $\zeta(p) = 0$. Theo @lem:jhol-power-series, áp dụng cho từng tọa độ, $u = \zeta^kh$ với $k \ge 1$ và $h(0) = c \ne 0$ trong $\mathbb{C}^n$. Vậy $|u| = |c|\,|\zeta|^k(1 + o(1))$, và $u^*\omega_0 = |u'|^2 \, dA$, trong đó $dA$ là phần tử diện tích của bản đồ và $|u'|^2 = k^2|c|^2|\zeta|^{2k - 2}(1 + o(1))$. Cho $0 < \delta < 1$. Với $x$ nhỏ, tập $\{|u| < x\}$ chứa đĩa có bán kính $\varrho$ với $|c|\varrho^k = (1 - \delta)x$. Diện tích của $u$ trên đĩa đó là
$$ k^2|c|^2 \cdot \frac{2\pi\varrho^{2k}}{2k}\,(1 + o(1)) = k\pi(1 - \delta)^2x^2\,(1 + o(1)) . $$
Vậy giới hạn của $a(x)/x^2$ ít nhất là $k\pi(1 - \delta)^2$ với mỗi $\delta$, do đó ít nhất là $k\pi \ge \pi$. Bất đẳng thức cuối của định lý suy ra khi $s \to r$.
:::

Định lý sai với các mặt không chỉnh hình: một ống mảnh quanh một đường cong đi qua hình cầu có diện tích nhỏ tùy ý. Nó cũng sai nếu bỏ điều kiện về tâm: một đường thẳng phức ở gần biên của hình cầu cắt ra một đĩa nhỏ. Nhưng ta có thể dùng mỗi điểm của đường cong làm tâm. Cho $u$ là một đường cong khác hằng trong $\mathbb{C}^n$ trên một $\Sigma$ compact liên thông có biên, và cho một điểm $u(p)$ có khoảng cách $s > 0$ đến $u(\partial\Sigma)$. Định lý cho hình cầu bán kính $s$ quanh $u(p)$, và cho thành phần chứa $p$ của nghịch ảnh của nó, nói rằng diện tích của $u$ ít nhất là $\pi s^2$. Vậy một đường cong có diện tích $A$ luôn ở trong khoảng cách $\sqrt{A/\pi}$ tính từ biên của nó.

::: example ex:jhol-quotient (Parabol trong các hình cầu)
Với $u(z) = (z, z^2)$, điều kiện $|u| < s$ là $|z|^2 + |z|^4 < s^2$, tức là $|z|^2 < \tau$ với $\tau = \frac12(\sqrt{1 + 4s^2} - 1)$. Vậy
$$ a(s) = \int_{|z|^2 < \tau} (1 + 4|z|^2) \, dA = \pi(\tau + 2\tau^2) = \pi(2s^2 - \tau) . $$ {#eq:jhol-parabola-ball}
Thương $a(s)/s^2$ tăng từ $\pi$ tại $s = 0$ đến $2\pi$ khi $s \to \infty$. Với $s = \frac12$, $1$ và $2$, nó là $1.1716\,\pi$, $1.3820\,\pi$ và $1.6096\,\pi$. Ở gần tâm, đường cong trông giống đường thẳng $w = 0$. Từ rất xa, nó trông giống một đường thẳng được phủ hai lần, vì $w$ là tọa độ lớn hơn và mỗi $w \ne 0$ có hai căn. @fig:jhol-monotone cho thấy đường cong và thương này.
:::

::: figure fig:jhol-monotone {fig=g16-jhol-monotone width=0.95}
(a) Các điểm của $w = z^2$ với $z$ và $w$ thực, và các hình cầu có bán kính $\frac12$, $1$ và $2$. (b) Thương $a(s)/(\pi s^2)$ của đường cong phức. Các chấm ứng với ba hình cầu. Các đường nét đứt ở các độ cao $1$ và $2$.
:::

::: check chk:jhol-minimal
1. Tính $\omega_0(v, w)$ và $|v \wedge w|$ với $v = (1, 0)$ và $w = (i, 1)$ trong $\mathbb{C}^2$. Không gian sinh bởi chúng có phải là một đường thẳng phức không?
2. Cho $u$ là hợp của $m$ đường thẳng phức qua $0$ trong $\mathbb{C}^n$. Thương $a(s)/s^2$ là bao nhiêu?
3. Chứng minh của @thm:jhol-monotonicity dùng việc $u$ là ánh xạ riêng ở chỗ nào?
:::
