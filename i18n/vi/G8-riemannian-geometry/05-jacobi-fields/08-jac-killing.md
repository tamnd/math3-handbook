---
title: "Trường từ đối xứng và tiêu điểm"
source: content/G8-riemannian-geometry/05-jacobi-fields/08-jac-killing.md
source_hash: "96b2842d"
translator: agent
reviewed_by: ""
---

## Trường Killing

::: proposition prop:jac-killing (Trường Killing là trường Jacobi)
Cho $X$ là một trường Killing trên $M$ và $\gamma \colon I \to M$ là một đường trắc địa. Khi đó $J(t) = X_{\gamma(t)}$ là một trường Jacobi dọc theo $\gamma$, với $J' = \nabla_{\gamma'} X$.
:::

::: proof
Cho $[a, b] \subseteq I$, và gọi $\psi_s$ là dòng của $X$. Miền xác định của nó mở (@thm:vff-fundamental-flows) và chứa tập compact $\{0\} \times \gamma([a, b])$. Vậy $f(s, t) = \psi_s(\gamma(t))$ xác định và trơn với $t \in [a, b]$ và $|s|$ nhỏ. Các ánh xạ $\psi_s$ là phép đẳng cự địa phương, vì $\mathcal{L}_X g = 0$. Vậy mỗi đường cong $t \mapsto f(s, t)$ là một đường trắc địa. Theo @thm:jac-equation, $\partial_s f(0, t) = X_{\gamma(t)}$ là một trường Jacobi trên $[a, b]$. Đạo hàm của nó là $\nabla_{\gamma'} X$ theo @thm:lcc-along-curve.
:::

Vậy khi có đủ nhiều phép đẳng cự, bạn tìm được mọi trường Jacobi mà không cần đến độ cong.

::: example ex:jac-cpn (Điểm liên hợp trong $\mathbb{C}P^n$)
Lấy mêtric của @def:rmet-fubini-study, với $K$ từ $1$ đến $4$. Cho $\pi \colon S^{2n+1} \to \mathbb{C}P^n$ là phép chiếu và
$$ \gamma(t) = \pi(c(t)) , \qquad c(t) = \cos t \, z + \sin t \, w , \qquad |z| = |w| = 1 , \quad \langle z, w \rangle_{\mathbb{C}} = 0 , $$
một đường trắc địa có tốc độ đơn vị (@ex:rgeo-cpn). Các ánh xạ unita của $\mathbb{C}^{n+1}$ tác động lên $\mathbb{C}P^n$ bằng các phép đẳng cự. Ta dùng những ánh xạ cố định $z$.

*Quay $w$ bằng một pha.* Ánh xạ với $w \mapsto e^{is} w$ và cố định $w^\perp$ biến $c$ thành $\cos t \, z + \sin t \, e^{is} w$. Đạo hàm tại $s = 0$ là $\sin t \, iw$. Ta cần phần ngang của nó, nên ta trừ đi phần dọc theo vectơ đơn vị $ic = \cos t \, iz + \sin t \, iw$ của thớ:
$$ \sin t \, iw - \sin^2 t \, (\cos t \, iz + \sin t \, iw) = \sin t \cos t \, (\cos t \, iw - \sin t \, iz) . $$ {#eq:jac-cpn-phase}
Dấu ngoặc cuối cùng là một vectơ đơn vị. Vậy trường Jacobi này có độ dài $|\sin t \cos t| = \frac{1}{2} |\sin 2t|$.

*Quay $w$ về phía $u$.* Cho $u$ là một vectơ đơn vị với $\langle z, u \rangle_{\mathbb{C}} = \langle w, u \rangle_{\mathbb{C}} = 0$. Ánh xạ quay cặp $(w, u)$ một góc $s$ cho $\cos t \, z + \sin t (\cos s \, w + \sin s \, u)$. Đạo hàm là $\sin t \, u$, một vectơ ngang có độ dài $|\sin t|$. Các vectơ $u$ lấp đầy một không gian thực có số chiều $2(n + 1) - 4 = 2n - 2$.

*Đây là tất cả.* Cả hai loại triệt tiêu tại $t = 0$. Đạo hàm của chúng tại đó là $iw$ và $u$. Không gian ngang tại $z$ có số chiều thực $2n$, và các vectơ vuông góc với $w$ trong đó được sinh bởi $iw$ và các $u$. Vậy ta có một cơ sở của không gian có số chiều $2n - 1$ gồm mọi trường Jacobi với $J(0) = 0$ và $J \perp \gamma'$. Với $J'(0) = a \, iw + b \, u$ và $|u| = 1$
$$ |J(t)|^2 = \tfrac{1}{4} a^2 \sin^2 2t + b^2 \sin^2 t , \qquad \theta(t) = \tfrac{1}{2} \sin 2t \, \sin^{2n-2} t = \sin^{2n-1} t \cos t . $$ {#eq:jac-cpn}
Đây là hai tỉ số trong @fig:jac-cpn. Một trường với $b \ne 0$ chỉ triệt tiêu tại các bội của $\pi$. Vậy các điểm liên hợp với $0 < t \le \pi$ là $\gamma(\frac{\pi}{2}) = [w]$ với bội $1$ và $\gamma(\pi) = [z]$ với bội $2n - 1$. Trong $\mathbb{C}P^2$, một hướng có $\frac{1}{2} \sin 2t$ và hai hướng có $\sin t$.

Điều này khớp với @cor:rcur-cpn: $K = 4$ với mặt phẳng của $w, iw$, và $\mathrm{sn}_4(t) = \frac{1}{2} \sin 2t$, còn $K = 1$ với các mặt phẳng của $w, u$. Với $n = 1$ thì không có $u$, và cả hai điểm liên hợp có bội $1$. Đây là mặt cầu bán kính $\frac{1}{2}$.
:::

::: figure fig:jac-cpn {fig=g8-jac-cpn width=1.0}
Các mặt cầu bán kính $r$ trong $\mathbb{C}P^2$. (a) Các tỉ số mà ánh xạ $\xi \mapsto \exp_p(r\xi)$ kéo giãn hướng $iw$ của pha, $\frac{1}{2} |\sin 2r|$, và các hướng $u$, $\sin r$. (b) Ảnh của một đường tròn nhỏ trong mặt phẳng của $u$ (nằm ngang) và $iw$ (thẳng đứng), với $r = \frac{\pi}{8}, \frac{\pi}{4}, \frac{3\pi}{8}, \frac{\pi}{2}$. Tại $\frac{\pi}{2}$, nó là một đoạn thẳng.
:::

Tại $r = \frac{\pi}{2}$, mặt cầu đã co lại dọc theo các đường tròn của pha thành tập mọi $[w]$ với $w \perp z$, tức là một $\mathbb{C}P^{n-1}$. Đây là quỹ tích liên hợp của $[z]$.

## Tiêu điểm

Bây giờ ta thay điểm đầu bằng một đa tạp con $S \subset M$, và lấy các đường trắc địa xuất phát vuông góc với $S$. Cho $p \in S$, cho $\nu$ là một vectơ pháp tuyến của $S$ tại $p$ với $\nu \ne 0$, và cho $\gamma(t) = \exp_p(t\nu)$ với $0 \le t \le b$. Gọi $S_\nu$ là ánh xạ đối xứng của $T_pS$ với $\langle S_\nu X, Y \rangle = \langle \mathrm{II}(X, Y), \nu \rangle$.

::: definition def:jac-focal (Tiêu điểm)
Một trường $S$-Jacobi dọc theo $\gamma$ là một trường Jacobi $J$ với
$$ J(0) \in T_pS , \qquad J'(0) + S_\nu J(0) \perp T_pS . $$ {#eq:jac-focal}
Với $0 < t_0 \le b$, điểm $\gamma(t_0)$ là một **tiêu điểm của một đa tạp con** $S$ dọc theo $\gamma$ nếu có một trường $S$-Jacobi $J \ne 0$ với $J(t_0) = 0$. Số chiều của không gian các trường này là bội của nó.
:::

::: proposition prop:jac-focal (Họ các đường trắc địa pháp tuyến)
Các trường $S$-Jacobi dọc theo $\gamma$ là các trường $\partial_s f(0, t)$ của các họ $f(s, t) = \exp(t \, \nu(s))$. Ở đây $\nu(s)$ là một trường pháp tuyến trơn của $S$ dọc theo một đường cong $\sigma(s)$ trong $S$ với $\sigma(0) = p$ và $\nu(0) = \nu$. Các trường này tạo thành một không gian có số chiều $n$.
:::

::: proof
Cho $f$ là một họ như vậy. Như trong chứng minh của @thm:jac-equation, nó tồn tại trên $[0, b]$ với $|s|$ nhỏ, và $J = \partial_s f(0, t)$ là một trường Jacobi. Khi đó $J(0) = \sigma'(0) \in T_pS$ và $J'(0) = D_s \nu(0)$. Với một trường tiếp xúc $Y(s)$ của $S$ dọc theo $\sigma$, ta có $\langle \nu, Y \rangle = 0$. Vậy $\langle D_s \nu, Y \rangle = -\langle \nu, D_s Y \rangle = -\langle \nu, \mathrm{II}(\sigma', Y) \rangle = -\langle S_\nu \sigma', Y \rangle$ tại $s = 0$. Đây là @eq:jac-focal.

Ngược lại, cho $J$ thỏa mãn @eq:jac-focal. Lấy một đường cong $\sigma$ trong $S$ với $\sigma'(0) = J(0)$. Gọi $W(s)$ là vectơ có được khi vận chuyển song song $\nu + sJ'(0)$ dọc theo $\sigma$ trong $M$, và gọi $\nu(s)$ là phần của $W(s)$ pháp tuyến với $S$. Với một trường pháp tuyến $\eta(s)$ dọc theo $\sigma$, $\langle W - \nu(s), \eta \rangle = 0$. Đạo hàm tại $s = 0$, nơi $W - \nu(s) = 0$, là $\langle J'(0) - D_s \nu(0), \eta \rangle = 0$. Vậy $D_s \nu(0)$ và $J'(0)$ có cùng phần pháp tuyến. Theo phần đầu của chứng minh và @eq:jac-focal, chúng có cùng phần tiếp xúc $-S_\nu J(0)$. Vậy họ của $\nu(s)$ có trường $J$.

Một trường $S$-Jacobi được cho bởi $J(0) \in T_pS$ và phần pháp tuyến của $J'(0)$, cả hai được chọn tùy ý. Các số chiều có tổng bằng $n$.
:::

Nếu $S$ là một điểm, thì điều kiện là $J(0) = 0$, và một tiêu điểm là một điểm liên hợp. Nói chung, $t\gamma'$ là một trường $S$-Jacobi không có không điểm nào với $t > 0$, nên bội không quá $n - 1$.

::: example ex:jac-centres (Tâm cong)
Cho $S \subset \mathbb{R}^n$ là một siêu mặt với vectơ pháp tuyến đơn vị $\nu$ tại $p$, và cho $e_i$ là các vectơ riêng của $S_\nu$ với các trị riêng $\kappa_i$. Trong $\mathbb{R}^n$, các trường Jacobi là hàm afin của $t$. Vậy các trường $S$-Jacobi là các tổng của $t\nu$ và
$$ J_i(t) = (1 - t\kappa_i) \, e_i . $$ {#eq:jac-centres}
Các tiêu điểm dọc theo $p + t\nu$ là các điểm $p + \frac{1}{\kappa_i} \nu$ với $\kappa_i > 0$. Chúng là các tâm cong ở phía này. Một $\kappa_i$ dương nghĩa là $S$ cong về phía $\nu$.

Với đường tròn bán kính $r$ trong mặt phẳng và vectơ pháp tuyến hướng vào trong $\nu = -x/r$, ta có $\kappa = \frac{1}{r}$ (so sánh với @ex:rcur-hypersurface, ở đó $\nu$ hướng ra ngoài). Vậy tâm đường tròn là tiêu điểm duy nhất. Với vectơ pháp tuyến hướng ra ngoài, $\kappa = -\frac{1}{r}$, và không có tiêu điểm nào.
:::

Với một đường cong phẳng, các tiêu điểm tạo thành đường túc bế của nó (@prop:scv-evolute-centres), tức là hình bao của các pháp tuyến (@fig:jac-focal). Như trong @eq:jac-envelope, với $\rho = \frac{1}{\kappa}$, đường túc bế có vận tốc $\rho' \nu$, và có điểm lùi ở nơi $\rho'$ đổi dấu.

::: figure fig:jac-focal {fig=g8-jac-focal width=0.8}
Các pháp tuyến của elip với các bán trục $2$ và $1.4$, vẽ ở phía trong cho đến tiêu điểm. Các tiêu điểm tạo thành đường cong đậm, tức là đường túc bế của elip. Nó có bốn điểm lùi, ứng với bốn đỉnh.
:::

::: check chk:jac-killing
1. Trường Jacobi nào dọc theo xích đạo của $S^2$ đến từ phép quay quanh trục đi qua hai cực? Trường nào đến từ một phép quay quanh một điểm của xích đạo?
2. Tìm các điểm liên hợp trên một đường trắc địa có độ dài $2\pi$ của $\mathbb{C}P^3$, cùng với các bội.
3. Tìm các tiêu điểm của một đường tròn bán kính $r$ trong $\mathbb{R}^3$, với một vectơ pháp tuyến đơn vị $\nu$ tạo góc $\beta$ với hướng về tâm.
:::
