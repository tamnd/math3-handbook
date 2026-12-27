---
title: "Trường symplectic và trường Hamilton"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/02-hflw-fields.md
source_hash: "4f83cc08"
translator: agent
reviewed_by: ""
---

Cho $(M, \omega)$ là một đa tạp symplectic. Trường $X_H$ của một hàm giữ nguyên dạng. Phần mở đầu cho thấy các trường khác cũng làm được điều này.

::: definition def:hflw-symplectic-field (Trường symplectic) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Một **trường vectơ symplectic** là một trường vectơ trơn $X$ trên $M$ với $L_X\omega = 0$. Nó là một [[hamiltonian-vector-field|trường Hamilton]] nếu $i_X\omega = dH$ với một hàm trơn $H$ trên $M$.
:::

Theo @thm:tlie-invariance, điều kiện $L_X\omega = 0$ nói rằng dòng của $X$ giữ nguyên $\omega$, ở những chỗ mà dòng được xác định. Vì $\omega$ đóng, công thức Cartan cho $L_X\omega = d(i_X\omega)$. Vậy
$$ X \text{ là symplectic} \iff i_X\omega \text{ đóng} , \qquad X \text{ là Hamilton} \iff i_X\omega \text{ khớp} . $$ {#eq:hflw-closed-exact}
Dạng $\omega$ không suy biến, nên $X \mapsto i_X\omega$ là một đẳng cấu tuyến tính từ các trường vectơ đến các $1$-dạng. Nó đưa tập các trường symplectic lên tập các dạng đóng, và đưa tập các trường Hamilton lên tập các dạng khớp. Trên một hình cầu nhỏ, mỗi $1$-dạng đóng là khớp (@thm:drc-poincare-lemma). Vậy mỗi trường symplectic là Hamilton ở gần mỗi điểm, và sự khác nhau có tính toàn cục.

::: proposition prop:hflw-exact-sequence (Các trường và đối đồng điều) {lean="none: Mathlib has no de Rham cohomology of manifolds"}
Cho $\mathfrak{X}(M, \omega)$ là không gian các trường symplectic. Trong dãy
$$ 0 \to H^0(M) \to C^\infty(M) \to \mathfrak{X}(M, \omega) \to H^1(M) \to 0 $$ {#eq:hflw-exact-sequence}
cho các ánh xạ là phép bao hàm của các hàm hằng địa phương, $H \mapsto X_H$, và $X \mapsto [i_X\omega]$. Khi đó ảnh của mỗi ánh xạ là hạt nhân của ánh xạ tiếp theo. Vậy các trường symplectic modulo các trường Hamilton đẳng cấu với $H^1(M)$.
:::

::: proof
Phép bao hàm là đơn ánh. Ta có $X_H = 0$ khi và chỉ khi $dH = 0$, tức là khi và chỉ khi $H$ là hằng địa phương (@prop:drc-h0). Lớp $[i_X\omega]$ bằng $0$ khi và chỉ khi $i_X\omega$ khớp, tức là khi và chỉ khi $X = X_H$ với một $H$ nào đó. Một lớp trong $H^1(M)$ chứa một dạng đóng $\alpha$, và $\alpha = i_X\omega$ với một trường $X$ duy nhất. Trường này là symplectic theo @eq:hflw-closed-exact.
:::

Nếu $H^1(M) = 0$, chẳng hạn trên $\mathbb{R}^{2n}$ và trên $S^2$, thì mỗi trường symplectic là Hamilton.

::: example ex:hflw-torus-fields (Các trường hằng trên mặt xuyến)
Trên $T^2$ với $\omega = dx \wedge dy$ cho $X = a\,\partial_x + b\,\partial_y$. Khi đó $i_X\omega = a\,dy - b\,dx$. Dạng này đóng, và tích phân của nó trên vòng $s \mapsto (0, s)$ là $a$, còn trên vòng $s \mapsto (s, 0)$ là $-b$. Tích phân của một dạng khớp trên một vòng là $0$. Vậy $X$ chỉ là Hamilton khi $a = b = 0$. Theo @prop:drc-torus các lớp $[dx]$ và $[dy]$ là một cơ sở của $H^1(T^2)$. Vậy mỗi trường symplectic trên $T^2$ là tổng của một trường hằng và trường của một hàm, theo đúng một cách.
:::

## Móc của hai trường symplectic

::: proposition prop:hflw-commutator (Các móc là Hamilton) {lean="none: Mathlib has no Lie derivative of differential forms on manifolds"}
Cho $X$ và $Y$ là các trường symplectic trên $M$. Khi đó
$$ i_{[X, Y]}\omega = d\bigl( \omega(Y, X) \bigr) . $$ {#eq:hflw-commutator}
Vậy $[X, Y]$ là trường Hamilton của hàm $\omega(Y, X)$.
:::

::: proof
Cho $Z$ là một trường vectơ. Theo @eq:tlie-lie-formula cho trường $X$ và dạng $\omega$, với $L_X\omega = 0$,
$$ \omega([X, Y], Z) = X\bigl( \omega(Y, Z) \bigr) - \omega(Y, [X, Z]) . $$
Theo cùng công thức đó cho $1$-dạng $i_Y\omega$, vế phải là $(L_X(i_Y\omega))(Z)$. Vì $i_Y\omega$ đóng, công thức Cartan cho $L_X(i_Y\omega) = d(i_X i_Y\omega) = d(\omega(Y, X))$.
:::

Với $X = X_f$ và $Y = X_g$, hàm này là $\omega(X_g, X_f) = -\{f, g\}$. Vậy $[X_f, X_g] = -X_{\{f, g\}}$, như trong @prop:cano-bracket-fields. Trên $\mathbb{R}^2$ với $f = q$ và $g = \frac12p^2$ ta thấy được dấu này. Ở đây $X_f = -\partial_p$ và $X_g = p\,\partial_q$, nên $[X_f, X_g] = -\partial_q$. Và $\{f, g\} = p$ có trường $\partial_q$.

Mệnh đề nói nhiều hơn công thức này, vì $X$ và $Y$ không nhất thiết có hàm. Trên mặt xuyến, hàm $\omega(Y, X)$ của hai trường hằng là hằng, và móc của chúng bằng $0$. Tổng quát, các trường symplectic là một đại số Lie, và móc gửi mỗi cặp vào không gian con các trường Hamilton. Vậy móc trên không gian thương bằng $0$, và nó không cho thêm cấu trúc nào trên $H^1(M)$. Đây là dấu hiệu đầu tiên cho thấy thông tin còn thiếu là một lớp cộng dồn dọc theo một đường. @sec:hflw-flux làm cho điều này trở nên chính xác.

::: check chk:hflw-fields
1. Với những hàm $u$ nào trên $T^2$ thì $u(x, y)\,\partial_x$ là một trường symplectic? Với những hàm nào trong số đó thì nó là Hamilton?
2. Trên $\mathbb{R}^2 \setminus \{ 0 \}$ cho $X = z/|z|^2$ là trường xuyên tâm. Chứng tỏ rằng nó là symplectic và không là Hamilton.
3. Cho $M$ có ba thành phần. Số chiều của hạt nhân của $H \mapsto X_H$ là bao nhiêu?
:::
