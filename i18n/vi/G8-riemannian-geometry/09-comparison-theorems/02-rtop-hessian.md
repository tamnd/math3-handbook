---
title: "So sánh Sturm và dạng Hesse"
source: content/G8-riemannian-geometry/09-comparison-theorems/02-rtop-hessian.md
source_hash: "adc9319b"
translator: agent
reviewed_by: ""
---

## Hai phương trình cấp hai

::: lemma lem:rtop-sturm (So sánh Sturm)
Cho $K \ge \kappa$ là các hàm liên tục trên $[0, b)$, trong đó $0 < b \le \infty$. Cho $f$ và $g$ liên tục trên $[0, b)$ và có cùng dữ kiện ban đầu: khi $t \to 0$, hoặc $f, g \to 0$ và $f', g' \to 1$, hoặc $f, g \to 1$ và $f', g' \to 0$. Giả sử trên $(0, b)$

1. hàm $f$ dương và thuộc lớp $C^2$ với $f'' + Kf \le 0$;
2. hàm $g$ thuộc lớp $C^2$ với $g'' + \kappa g \ge 0$ ở gần mỗi $t$ có $g(t) > 0$.

Khi đó trên $(0, b)$
$$ g \ge f > 0 , \qquad \frac{f}{g} \text{ giảm} , \qquad \frac{f'}{f} \le \frac{g'}{g} . $$ {#eq:rtop-sturm}
Bất đẳng thức cuối là ngặt tại $t$ nếu $K > \kappa$ tại một điểm nào đó của $(0, t)$.
:::

Một hàm giảm có thể là hằng trên một khoảng.

::: proof
*Kế hoạch: hàm $f'g - fg'$ không thể tăng.*

Theo dữ kiện ban đầu, $g > 0$ trên một khoảng $(0, b_1)$ nào đó. Lấy $b_1 \le b$ lớn nhất. Trên $(0, b_1)$, đặt $W = f'g - fg'$. Khi đó
$$ W' = f''g - fg'' \le -Kfg + \kappa fg \le 0 , $$ {#eq:rtop-wronskian}
và $W(t) \to 0$ khi $t \to 0$, với cả hai loại dữ kiện ban đầu. Vậy $W \le 0$. Đây là bất đẳng thức cuối của @eq:rtop-sturm, và nó cho $(\frac{f}{g})' = \frac{W}{g^2} \le 0$. Khi $t \to 0$, thương $\frac{f}{g}$ tiến đến $1$, nên $f \le g$ trên $(0, b_1)$. Nếu $b_1 < b$, thì $g(b_1) \ge f(b_1) > 0$ theo tính liên tục, và $b_1$ không phải là lớn nhất. Vậy $b_1 = b$. Nếu $K > \kappa$ tại một điểm, thì $W' < 0$ tại đó, và $W < 0$ kể từ sau điểm đó.
:::

Vậy nghiệm ứng với $K$ lớn hơn thì nhỏ hơn, và nó đạt đến $0$ trước (@fig:rtop-sturm). Nếu $f'' + Kf = 0$ và $g'' + \kappa g = 0$ với $f(0) = g(0) = 0$, thì $g$ không có không điểm nào trước không điểm đầu tiên của $f$. Đây là định lý cổ điển của Sturm. Ta dùng bổ đề này cho độ dài của các trường Jacobi và các hàm tương tự dọc theo một đường trắc địa. Ta gọi đó là **so sánh Sturm dọc theo một đường trắc địa**.

::: figure fig:rtop-sturm {fig=g8-rtop-sturm width=1.0}
(a) Nghiệm của $f'' + Kf = 0$ có $f(0) = 0$, $f'(0) = 1$ với $K(t) = \frac34 + \frac14 \sin 3t$ (nét đậm). Vì $\frac12 \le K \le 1$, nó nằm giữa $\sin t$ (ở dưới) và $\sqrt2 \sin\frac{t}{\sqrt2}$ (ở trên). Không điểm đầu tiên $3.6446$ của nó nằm giữa $\pi$ và $\sqrt2 \, \pi$. (b) Các thương $\frac{f'}{f}$ của ba hàm có cùng thứ tự đó.
:::

## Dạng Hesse của khoảng cách

Cho $M$ đầy đủ và liên thông, $n \ge 2$, $p \in M$ và $r(x) = d(p, x)$. Theo @thm:svar-cut-domain, $r = |\exp_p^{-1}|$ trơn trên $M \setminus (\operatorname{Cut}(p) \cup \{p\})$. Theo bổ đề Gauss, gradient của nó là vận tốc $\partial_r$ của các đường trắc địa có tốc độ đơn vị xuất phát từ $p$. Vì $\nabla_{\partial_r} \partial_r = 0$, ta có $\operatorname{Hess} r(\partial_r, \cdot) = 0$. Với $w \perp \partial_r$ tại $\gamma(t)$, đoạn văn sau @prop:jac-radial cho thấy $\nabla_w \partial_r = U(t) w$, nên
$$ \operatorname{Hess} r(w, w) = \langle U(t) w, w \rangle . $$ {#eq:rtop-hess-u}
Trong $M_k^2$ ta có $U = \frac{\mathrm{cs}_k}{\mathrm{sn}_k}$. Định lý tiếp theo là **định lý so sánh dạng Hesse**. Một bất đẳng thức giữa các dạng song tuyến tính đối xứng nghĩa là nó đúng với mỗi cặp $(w, w)$.

::: theorem thm:rtop-hessian (So sánh dạng Hesse)
Cho $M$ đầy đủ và liên thông, $n \ge 2$, $p \in M$, $r = d(p, \cdot)$ và $k \in \mathbb{R}$.

1. Nếu $K \ge k$, thì trên $M \setminus (\operatorname{Cut}(p) \cup \{p\})$ ta có $r < D_k$ và
$$ \operatorname{Hess} r \le \frac{\mathrm{cs}_k(r)}{\mathrm{sn}_k(r)} \, (g - dr^2) . $$ {#eq:rtop-hess-upper}
2. Nếu $K \le k$, thì tại các điểm của $M \setminus (\operatorname{Cut}(p) \cup \{p\})$ có $r < D_k$
$$ \operatorname{Hess} r \ge \frac{\mathrm{cs}_k(r)}{\mathrm{sn}_k(r)} \, (g - dr^2) . $$ {#eq:rtop-hess-lower}

Tại $\gamma(t)$, trong đó $\gamma$ là đường trắc địa có tốc độ đơn vị xuất phát từ $p$, chỉ cần cận của $K$ đúng với các mặt phẳng chứa $\gamma'(s)$, $0 \le s \le t$. Nếu cận đó là ngặt với mọi mặt phẳng này tại một $s \in (0, t)$, thì @eq:rtop-hess-upper và @eq:rtop-hess-lower là ngặt với $w \perp \gamma'(t)$, $w \ne 0$.
:::

::: proof
Cả hai vế bằng $0$ nếu một đối số là $\partial_r$. Vậy cho $\gamma = \gamma_\xi$, $0 < t_0 < c(\xi)$, và cho $w \perp \gamma'(t_0)$ là một vectơ đơn vị. Cho đến $c(\xi)$ không có điểm liên hợp nào (@thm:svar-cut-characterization), nên $U$ xác định trên $(0, c(\xi))$.

*1.* Cho $E$ là trường song song dọc theo $\gamma$ với $E(t_0) = w$, và $u = \langle UE, E \rangle$. Theo @eq:jac-radial và bất đẳng thức Cauchy-Schwarz
$$ u' = -|UE|^2 - K(E, \gamma') \le -u^2 - K(E, \gamma') . $$ {#eq:rtop-riccati}
Theo @prop:jac-radial, $u = \frac{1}{t} + O(t)$. Vậy $f(t) = t \exp \int_0^t (u(s) - \frac{1}{s}) \, ds$ xác định và dương trên $(0, c(\xi))$. Nó thỏa mãn $f' = uf$, do đó $f \to 0$ và $f' \to 1$ khi $t \to 0$, và $f'' = (u' + u^2) f \le -K(E, \gamma') f$. So sánh $f$ với $\mathrm{sn}_k$ theo @lem:rtop-sturm, với $\kappa = k$. Ta được $\mathrm{sn}_k \ge f > 0$ trên $(0, c(\xi))$, nên $c(\xi) \le D_k$. Hơn nữa $u = \frac{f'}{f} \le \frac{\mathrm{cs}_k}{\mathrm{sn}_k}$. Tại $t_0$, đây là khẳng định.

*2.* Cho $J$ là trường Jacobi pháp tuyến với $J(0) = 0$ và $J(t_0) = w$. Nó không có không điểm nào trong $(0, c(\xi))$. Ở đó $|J|' = \frac{\langle J, J' \rangle}{|J|}$ và
$$ |J|'' = \frac{|J'|^2 |J|^2 - \langle J, J' \rangle^2}{|J|^3} - \frac{\langle R(J, \gamma')\gamma', J \rangle}{|J|} \ge -K(J, \gamma') \, |J| \ge -k|J| . $$ {#eq:rtop-length}
So sánh $\mathrm{sn}_k$ với $\frac{|J|}{|J'(0)|}$ theo @lem:rtop-sturm, với $\kappa = K(J, \gamma')$, trên phần của $(0, c(\xi))$ nằm dưới $D_k$. Vì $J' = UJ$, bổ đề cho
$$ \frac{\mathrm{cs}_k}{\mathrm{sn}_k} \le \frac{|J|'}{|J|} = \frac{\langle UJ, J \rangle}{|J|^2} . $$
Tại $t_0$, đây là khẳng định. Trong cả hai phần, câu cuối của @lem:rtop-sturm cho bất đẳng thức ngặt.
:::

Hàm $\mathrm{md}_k \circ r$ tốt hơn $r$, vì nó xử lý mọi hướng theo cùng một cách. Theo @eq:rtop-md, dạng Hesse của nó là $\mathrm{sn}_k(r) \operatorname{Hess} r + \mathrm{cs}_k(r) \, dr^2$. Vậy với $K \ge k$, trên $M \setminus \operatorname{Cut}(p)$,
$$ \operatorname{Hess}(\mathrm{md}_k \circ r) \le \mathrm{cs}_k(r) \, g . $$ {#eq:rtop-md-hessian}
Tại $p$, bất đẳng thức đúng theo tính liên tục, vì $r^2$ trơn ở đó và $\mathrm{md}_k(r)$ là một hàm trơn của $r^2$. Với $K \le k$ và $r < D_k$, bất đẳng thức ngược lại đúng.

::: example ex:rtop-paraboloid-circle (Một đường tròn trên một mặt paraboloid)
Trên $z = \frac12 (x^2 + y^2)$, cho $p$ là điểm thấp nhất. Đường cong $z = \frac12$ là đường tròn bán kính $1$ quanh trục, và các điểm của nó cách $p$ một khoảng $r = \frac12(\sqrt2 + \operatorname{arsinh} 1) = 1.14779$ (@ex:svar-paraboloid). Trong một mêtric $dr^2 + f(r)^2 d\theta^2$, các trường Jacobi xuất phát từ tâm bằng $f(r)$ nhân với một trường song song, nên $\operatorname{Hess} r = \frac{f'}{f}$ trên tiếp tuyến của một đường tròn. Ở đây $f$ là khoảng cách đến trục, và $\frac{f'}{f} = \frac{1}{\sqrt2} = 0.70711$. Vì $0 < K \le 1$, số này phải nằm giữa $\cot r = 0.45018$ và $\frac1r = 0.87124$.
:::

::: check chk:rtop-hessian
1. Phần nào của @thm:rtop-hessian đúng trên $\mathbb{C}P^n$ với $1 \le K \le 4$, với $k$ nào, và cho đến $r$ nào?
2. Tại sao $r < D_k$ là một giả thiết trong phần 2 mà không phải trong phần 1?
3. Cho $K \ge 0$. Chứng minh rằng $\frac12 r^2$ có $\operatorname{Hess}(\frac12 r^2) \le g$ ở ngoài quỹ tích cắt. Khi nào đẳng thức xảy ra?
:::
