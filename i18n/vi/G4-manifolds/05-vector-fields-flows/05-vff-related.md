---
title: Trường liên hệ và đẩy tiến
source: content/G4-manifolds/05-vector-fields-flows/05-vff-related.md
source_hash: "62b8baca"
translator: agent
reviewed_by: ""
---

Một ánh xạ trơn $F \colon M \to N$ chuyển các vectơ tiếp xúc về phía trước bằng vi phân của nó. Nó không phải lúc nào cũng chuyển một trường vectơ thành một trường vectơ: hai điểm có cùng ảnh có thể cho hai vectơ khác nhau tại ảnh đó, và các điểm nằm ngoài ảnh không nhận được vectơ nào. Vì vậy ta hỏi khi nào một trường trên $N$ khớp với một trường trên $M$.

::: definition def:vff-related (Các trường liên hệ)
Cho $F \colon M \to N$ là ánh xạ trơn, và cho $X$ và $Y$ là các trường vectơ trơn trên $M$ và $N$. Khi đó $X$ và $Y$ **liên hệ** qua $F$, hay liên hệ $F$, khi
$$ dF_p(X_p) = Y_{F(p)} \qquad \text{với mọi } p \in M . $$ {#eq:vff-related}
:::

::: lean def:vff-related
:::

::: example ex:vff-related-circle (Đường thẳng và đường tròn)
Cho $F \colon \mathbb{R} \to S^1$, $F(t) = (\cos t, \sin t)$. Vi phân biến $d/dt$ tại $t$ thành vận tốc của $F$ tại $t$, tức là $\partial_\theta$ tại $F(t)$. Vậy $d/dt$ và trường quay $\partial_\theta$ của @ex:vff-circle liên hệ $F$. Trường $t \, d/dt$ không liên hệ với trường nào của $S^1$, vì các điểm $0$ và $2\pi$ có cùng ảnh nhưng $d F(t\, d/dt)$ bằng $0$ tại điểm thứ nhất và bằng $2\pi \, \partial_\theta$ tại điểm thứ hai.
:::

Phép bao hàm $\iota \colon S^2 \to \mathbb{R}^3$ cho một ví dụ thứ hai. Theo @prop:vff-restriction, trường $Z = (-y, x, 0)$ của $\mathbb{R}^3$ thu hẹp thành một trường trên $S^2$, và với $d\iota$ là phép đồng nhất của @prop:sie-tangent-subspace, hai trường này liên hệ $\iota$.

::: lemma lem:vff-related-functions (Các trường liên hệ tác động lên hàm) {lean="none: thư viện này chưa phát biểu kết quả này"}
$X$ và $Y$ liên hệ $F$ khi và chỉ khi $X(f \circ F) = (Yf) \circ F$ với mỗi $f \in C^\infty(N)$.
:::

::: proof
Tại $p$, vế trái là $X_p(f \circ F) = dF_p(X_p) f$ theo @def:tgt-differential, và vế phải là $Y_{F(p)} f$. Hai vectơ tiếp xúc tại $F(p)$ bằng nhau khi chúng bằng nhau trên mọi hàm trơn.
:::

## Đẩy tiến

Nếu $F$ là một vi phôi thì mỗi điểm của $N$ là ảnh của đúng một điểm của $M$, và mỗi trường trên $M$ có một trường tương ứng trên $N$.

::: definition def:vff-pushforward (Đẩy tiến)
Cho $F \colon M \to N$ là một vi phôi và $X$ là một trường vectơ trơn trên $M$. **Đẩy tiến của trường vectơ** $X$ qua $F$ là trường $F_*X$ trên $N$ với
$$ (F_*X)_q = dF_{F^{-1}(q)}\big( X_{F^{-1}(q)} \big) . $$ {#eq:vff-pushforward}
:::

::: lean def:vff-pushforward
:::

Xem như một ánh xạ $N \to TN$, $F_*X = dF \circ X \circ F^{-1}$ là hợp của các ánh xạ trơn theo @prop:tgt-global-differential. Vậy $F_*X$ trơn. Nó là trường duy nhất trên $N$ liên hệ $F$ với $X$. Trên các hàm, @lem:vff-related-functions cho $(F_*X)f = \big( X(f \circ F) \big) \circ F^{-1}$. Trong bản đồ, các thành phần của $F_*X$ tại $F(p)$ là ma trận Jacobi của biểu diễn địa phương của $F$ áp dụng vào các thành phần của $X$ tại $p$.

## Các trường liên hệ có các dòng liên hệ

::: proposition prop:vff-related-flows (Các dòng liên hệ) {lean="none: phát biểu dùng dòng cực đại của một trường vectơ, mà thư viện này chưa định nghĩa"}
Cho $F \colon M \to N$ là ánh xạ trơn, và cho $X$ trên $M$ và $Y$ trên $N$ liên hệ $F$, với các dòng $\theta$ và $\psi$.

1. Nếu $\gamma$ là một đường cong tích phân của $X$ thì $F \circ \gamma$ là một đường cong tích phân của $Y$.
2. Với mỗi $t$, $F(M_t) \subseteq N_t$ và $\psi_t \circ F = F \circ \theta_t$ trên $M_t$.
3. Nếu $F$ là một vi phôi thì dòng của $F_*X$ là $\psi_t = F \circ \theta_t \circ F^{-1}$.
:::

::: proof
1. Theo @thm:tgt-chain-rule và @eq:vff-related, $(F \circ \gamma)'(t) = dF\big( \gamma'(t) \big) = dF\big( X_{\gamma(t)} \big) = Y_{F(\gamma(t))}$.
2. Cho $p \in M$. Theo mục 1, $F \circ \gamma_p$ là một đường cong tích phân của $Y$ trên $J_p$ xuất phát tại $F(p)$. Theo @thm:vff-integral-curves, $J_p \subseteq J_{F(p)}$ và $F(\gamma_p(t)) = \gamma_{F(p)}(t)$ với $t \in J_p$.
3. Áp dụng mục 2 cho $F$, với $X$ và $F_*X$. Rồi áp dụng nó cho $F^{-1}$, với $F_*X$ và $X$, là hai trường liên hệ $F^{-1}$. Hai bao hàm thức cho $F(M_t) = N_t$.
:::

## Trường quay trong một bản đồ

Bản đồ chiếu nổi $\varphi_N(x, y, z) = (x, y)/(1 - z)$ của @eq:smf-stereographic là một vi phôi từ $S^2 \setminus \{N\}$ lên $\mathbb{R}^2$. Nó không làm thay đổi $z$, và nó giao hoán với các phép quay quanh trục $z$:
$$ \varphi_N(R_t \, p) = \frac{1}{1 - z} \begin{pmatrix} x\cos t - y\sin t \\ x\sin t + y\cos t \end{pmatrix} = \rho_t \, \varphi_N(p) , $$
trong đó $\rho_t$ là phép quay mặt phẳng một góc $t$. Theo @prop:vff-related-flows, trường $(\varphi_N)_*Z$ có dòng $\rho_t$, nên nó là trường quay của mặt phẳng:
$$ (\varphi_N)_* Z = -u^2 \, \frac{\partial}{\partial u^1} + u^1 \, \frac{\partial}{\partial u^2} . $$ {#eq:vff-stereographic-rotation}
Một phép tính trực tiếp cũng cho kết quả này: vi phân của $\varphi_N$ biến $(-y, x, 0)$ thành $(-y, x)/(1 - z) = (-u^2, u^1)$, vì đạo hàm theo vectơ này không làm thay đổi $z$. @fig:vff-stereographic-rotation vẽ bốn vĩ tuyến và ảnh của chúng, là các đường tròn tâm gốc tọa độ. Các vĩ tuyến ở nửa phía nam đi vào bên trong đường tròn đơn vị, còn các vĩ tuyến ở nửa phía bắc nằm bên ngoài nó. Không điểm của $Z$ tại cực nam là không điểm của trường trên mặt phẳng tại gốc tọa độ.

::: figure fig:vff-stereographic-rotation {fig=g4-vff-stereographic-rotation width=1.0}
(a) Trường quay $Z$ trên $S^2$ dọc theo bốn vĩ tuyến, tại các vĩ độ $-50°$, $-20°$, $10°$ và $35°$. (b) Ảnh của chúng qua bản đồ $\varphi_N$: các đường tròn tâm gốc tọa độ với trường $(-u^2, u^1)$, cùng màu như trên. Đường tròn tại vĩ độ $v$ có bán kính $\cos v/(1 - \sin v)$.
:::

Phép tính tương tự đúng cho mỗi phép quay giữ cố định trục qua $N$, và sai với các phép quay khác. Với trường quay quanh trục $x$, đẩy tiến qua $\varphi_N$ là một trường của mặt phẳng có các không điểm tại $(\pm 1, 0)$, ảnh của các điểm bất động $(\pm 1, 0, 0)$. Các đường cong của nó là các đường tròn bao quanh các không điểm này, cùng với một đường thẳng, như @exr:vff-stereographic-x yêu cầu bạn chứng minh.

::: check chk:vff-related
1. Cho $F(x) = 2x$ trên $\mathbb{R}$. Tìm $F_*(d/dx)$ và $F_*(x \, d/dx)$.
2. Cho $F \colon \mathbb{R}^2 \to \mathbb{R}$, $F(x, y) = x$. Trường $\partial/\partial x + y \, \partial/\partial y$ có liên hệ $F$ với $d/dx$ không?
3. Ảnh của xích đạo của $S^2$ qua $\varphi_N$ là gì?
:::
