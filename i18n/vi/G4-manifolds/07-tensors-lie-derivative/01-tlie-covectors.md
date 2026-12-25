---
title: Trường đối vectơ
source: content/G4-manifolds/07-tensors-lie-derivative/01-tlie-covectors.md
source_hash: "12883678"
translator: agent
reviewed_by: ""
---

Chương 2 gắn với mỗi điểm $p$ của một đa tạp $M$ không gian đối tiếp xúc $T_p^*M$, tức đối ngẫu của $T_pM$, và gom các không gian này thành phân thớ đối tiếp xúc $T^*M$ (@def:tgt-cotangent-bundle). Theo @sec:vbd-constructions, $T^*M$ là phân thớ đối ngẫu $(TM)^*$, một phân thớ vectơ hạng $n$. Một trường vectơ là một lát cắt của $TM$. Tương tự, một trường đối vectơ là một lát cắt của $T^*M$.

::: definition def:tlie-covector-field (Trường đối vectơ)
Cho $M$ là một đa tạp trơn. Một **trường đối vectơ** trên $M$ là một lát cắt $\omega$ của phân thớ đối tiếp xúc $T^*M$ (@def:vbd-section): nó gán cho mỗi điểm $p$ một đối vectơ $\omega_p \in T_p^*M$. Nó là một **trường đối vectơ trơn** khi $\omega \colon M \to T^*M$ trơn. Các trường đối vectơ trơn trên $M$ tạo thành một không gian vectơ $\mathfrak{X}^*(M)$.
:::

::: lean def:tlie-covector-field
:::

Trường đối vectơ còn được gọi là 1-dạng, như trong N2, nơi một [[one-form|1-dạng]] trên một tập mở của $\mathbb{R}^n$ là một trường các hàm tuyến tính trên $\mathbb{R}^n$ (@def:differential-1-form). Trong một bản đồ $(U, (x^i))$, các đối vectơ $dx^1|_p, \dots, dx^n|_p$ là cơ sở đối ngẫu của $\partial/\partial x^1|_p, \dots, \partial/\partial x^n|_p$ (@prop:tgt-dual-basis). Vậy mỗi trường đối vectơ có các thành phần trên $U$:
$$ \omega = \sum_{i=1}^n \omega_i \, dx^i , \qquad \omega_i(p) = \omega_p\Big( \frac{\partial}{\partial x^i}\Big|_p \Big) . $$ {#eq:tlie-covector-components}
Trong bản đồ tự nhiên của $T^*M$, biểu diễn địa phương của $\omega$ là $\mathbf{x} \mapsto (\mathbf{x}, \omega_1, \dots, \omega_n)$. Vậy $\omega$ trơn đúng khi các thành phần của nó là các hàm trơn trong mọi bản đồ của một tập bản đồ. Một trường đối vectơ và một trường vectơ cho một hàm $\omega(X)$, với $\omega(X)(p) = \omega_p(X_p)$. Trong một bản đồ, $\omega(X) = \sum_i \omega_i X^i$, nên $\omega(X)$ trơn khi $\omega$ và $X$ trơn.

::: example ex:tlie-differential (Vi phân của một hàm)
Cho $f \in C^\infty(M)$. Các vi phân $df_p$ của @def:tgt-differential tạo thành một trường đối vectơ $df$, với $df(X) = Xf$ cho mỗi trường vectơ $X$. Theo @eq:tgt-df-coordinates, các thành phần của nó trong một bản đồ là các đạo hàm riêng $\partial f/\partial x^i$, và chúng trơn. Vậy $df$ là một trường đối vectơ trơn. Các hàm tọa độ cho các trường đối vectơ $dx^i$ trên $U$, với các thành phần hằng $\delta^i_j$.
:::

Không phải trường đối vectơ nào cũng là một vi phân. Nếu $\omega = df$ trên một bản đồ thì $\omega_i = \partial f/\partial x^i$, và đẳng thức của các đạo hàm riêng hỗn hợp cho
$$ \frac{\partial \omega_i}{\partial x^j} = \frac{\partial \omega_j}{\partial x^i} \qquad \text{với mọi } i, j . $$ {#eq:tlie-closed}
Trường $x \, dy$ trên $\mathbb{R}^2$ không qua được phép thử này, vì $\partial x/\partial x = 1$ và $\partial 0/\partial y = 0$. Vậy $x \, dy$ không phải là $df$ với bất kỳ hàm $f$ nào, trên bất kỳ tập mở nào. Phép thử @eq:tlie-closed là phép thử cho một [[closed-field|trường đóng]] của N2 (@def:closed-field). Dạng góc dưới đây qua được phép thử này, nhưng vẫn không phải là một vi phân.

## Kéo lùi

Một ánh xạ trơn $F \colon M \to N$ mang các vectơ tiếp xúc về phía trước, bằng vi phân của nó. Nó mang các đối vectơ về phía sau. Với một trường đối vectơ $\omega$ trên $N$, kéo lùi $F^*\omega$ là trường đối vectơ trên $M$ với
$$ (F^*\omega)_p(v) = \omega_{F(p)}\big( dF_p(v) \big) , \qquad v \in T_pM . $$ {#eq:tlie-pullback-covector}
Ở đây $F$ có thể là một ánh xạ trơn bất kỳ. Một trường vectơ chỉ có thể được đẩy tiến bởi một vi phôi (@def:vff-pushforward), vì một ánh xạ có thể gửi hai điểm vào cùng một điểm và không nhất thiết là toàn ánh. Một trường đối vectơ trên $N$ có một giá trị tại mỗi điểm $F(p)$, nên nó kéo lùi được qua mọi ánh xạ.

Trong các bản đồ $(x^i)$ của $M$ và $(y^j)$ của $N$, đặt $v = \partial/\partial x^i$ vào @eq:tlie-pullback-covector. Khi đó $dF_p(\partial/\partial x^i) = \sum_j (\partial F^j/\partial x^i) \, \partial/\partial y^j$, trong đó $F^j = y^j \circ F$, nên
$$ F^*\Big( \sum_j \omega_j \, dy^j \Big) = \sum_{i, j} (\omega_j \circ F) \, \frac{\partial F^j}{\partial x^i} \, dx^i . $$ {#eq:tlie-pullback-coordinates}
Ta thế $y^j = F^j(\mathbf{x})$ và $dy^j = \sum_i (\partial F^j/\partial x^i) \, dx^i$, như trong giải tích. Các thành phần trơn, nên $F^*\omega$ trơn. Quy tắc dây chuyền (@thm:tgt-chain-rule) cho các quy tắc
$$ F^*(df) = d(f \circ F) , \qquad F^*(h \, \omega) = (h \circ F) \, F^*\omega , \qquad (G \circ F)^* = F^* \circ G^* , $$ {#eq:tlie-pullback-rules}
với $f, h \in C^\infty(N)$ và các ánh xạ trơn $F \colon M \to N$ và $G \colon N \to P$. Với quy tắc thứ nhất, $(F^*df)_p(v) = df_{F(p)}(dF_p v) = d(f \circ F)_p(v)$. Khi $M$ là một đa tạp con của $N$ và $F = \iota$ là phép bao hàm, $\iota^*\omega$ là thu hẹp của $\omega$ lên các vectơ tiếp xúc với $M$.

::: example ex:tlie-polar-pullback (Tọa độ cực)
Cho $P(r, t) = (r\cos t, r\sin t)$ trên $(0, \infty) \times \mathbb{R}$. Với $dx = \cos t \, dr - r\sin t \, dt$ và $dy = \sin t \, dr + r\cos t \, dt$,
$$ P^*(-y \, dx + x \, dy) = -r\sin t(\cos t \, dr - r\sin t \, dt) + r\cos t(\sin t \, dr + r\cos t \, dt) = r^2 \, dt . $$
Vậy trường đối vectơ $\omega = (-y \, dx + x \, dy)/(x^2 + y^2)$ kéo lùi thành $P^*\omega = dt$.
:::

## Dạng góc

Trường đối vectơ $\omega$ của @ex:tlie-polar-pullback được xác định trên toàn bộ $\mathbb{R}^2 \setminus \{0\}$, và các thành phần của nó là các thành phần của [[angle-field|trường góc]] của N2 (@eq:li-angle-field). Trên mặt phẳng bỏ đi một tia, góc $\theta$ là một hàm trơn, và $d\theta = \omega$ theo @ex:tgt-polar-covectors. Vì lý do này, $\omega$ được gọi là dạng góc và được viết là $d\theta$, mặc dù không có hàm $\theta$ nào trơn trên toàn bộ $\mathbb{R}^2 \setminus \{0\}$. @fig:tlie-angle-form cho thấy lý do: các đường mức của $\theta$ là các tia, và khi đi một vòng quanh gốc tọa độ, $\theta$ tăng thêm $2\pi$.

::: figure fig:tlie-angle-form {fig=g4-tlie-angle-form width=1.0}
Dạng góc. (a) Các đường mức $\theta = k\pi/6$ của góc trên mặt phẳng bỏ đi nửa trục $x$ âm, với $\theta \in (-\pi, \pi)$. Mỗi đối vectơ $d\theta_p$ bằng $0$ trên tia đi qua $p$, và các đường dồn lại gần gốc tọa độ, nơi $\lVert d\theta_p \rVert = 1/r$ lớn. (b) Đồ thị của $\theta$ dọc theo đường tròn đơn vị, với $\theta \in (-\pi, \pi)$. Nó nhảy một bước $2\pi$ tại vết cắt, trong khi $d\theta$ trơn ở đó.
:::

Để kiểm tra xem một trường đối vectơ có phải là một vi phân hay không, ta tích phân nó dọc theo các đường cong, như trong N2. Một đường cong $\gamma \colon [a, b] \to M$ là trơn từng khúc khi nó liên tục và trơn trên mỗi khoảng của một phân hoạch $a = t_0 < t_1 < \dots < t_k = b$.

::: definition def:tlie-line-integral (Tích phân đường của một trường đối vectơ)
Cho $\omega$ là một trường đối vectơ trơn trên $M$, và cho $\gamma \colon [a, b] \to M$ trơn từng khúc với phân hoạch $t_0 < \dots < t_k$. Tích phân đường của $\omega$ dọc theo $\gamma$ là
$$ \int_\gamma \omega = \sum_{m=1}^k \int_{t_{m-1}}^{t_m} \omega_{\gamma(t)}\big( \gamma'(t) \big) \, dt . $$ {#eq:tlie-line-integral}
:::

::: lean def:tlie-line-integral
:::

Nếu $\gamma$ nằm trong một bản đồ, @eq:tlie-covector-components cho $\omega_{\gamma(t)}(\gamma'(t)) = \sum_i \omega_i(\gamma(t)) \, (\gamma^i)'(t)$. Vậy tích phân đường này là tích phân đường của trường vectơ $(\omega_1, \dots, \omega_n)$ dọc theo đường cong $\gamma$ trong tọa độ, theo nghĩa của @def:line-integral-vector. Ba quy tắc suy ra từ định nghĩa.

1. Một phép đổi tham số giữ nguyên hướng không làm thay đổi $\int_\gamma \omega$, và một phép đổi tham số đảo hướng làm đổi dấu. Đây là quy tắc đổi biến, vì vận tốc của $\gamma \circ \phi$ là $\phi'(s) \, \gamma'(\phi(s))$.
2. $\int_\gamma df = f(\gamma(b)) - f(\gamma(a))$. Thật vậy, $df(\gamma'(t)) = (f \circ \gamma)'(t)$, và định lý cơ bản của giải tích áp dụng được trên mỗi khoảng của phân hoạch.
3. $\int_\gamma F^*\omega = \int_{F \circ \gamma} \omega$ với một ánh xạ trơn $F$, vì $(F^*\omega)(\gamma'(t)) = \omega(dF(\gamma'(t))) = \omega((F \circ \gamma)'(t))$.

Vậy tích phân đường của một vi phân dọc theo một đường cong đóng, tức đường cong có $\gamma(a) = \gamma(b)$, bằng $0$.

::: proposition prop:tlie-angle-form (Dạng góc không phải là một vi phân) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $\omega = (-y \, dx + x \, dy)/(x^2 + y^2)$ trên $\mathbb{R}^2 \setminus \{0\}$, và cho $\iota \colon S^1 \to \mathbb{R}^2 \setminus \{0\}$ là phép bao hàm.

1. $\omega$ thỏa @eq:tlie-closed, và $\omega = d\theta$ trên mỗi tập mở mà trên đó một hàm góc $\theta$ trơn.
2. Tích phân đường của $\omega$ khi đi một vòng quanh đường tròn đơn vị $c(t) = (\cos t, \sin t)$, $t \in [0, 2\pi]$, bằng $2\pi$.
3. Không có hàm trơn $f$ nào trên $\mathbb{R}^2 \setminus \{0\}$ với $df = \omega$.
4. Trường đối vectơ $\iota^*\omega$ trên $S^1$ không có không điểm, và không có hàm trơn $f$ nào trên $S^1$ với $df = \iota^*\omega$.
:::

::: proof
1. $\partial_y(-y/r^2) = (y^2 - x^2)/r^4 = \partial_x(x/r^2)$, với $r^2 = x^2 + y^2$. Khẳng định thứ hai là @ex:tgt-polar-covectors.
2. $c = P \circ \sigma$ với $\sigma(t) = (1, t)$, nên theo quy tắc 3 và @ex:tlie-polar-pullback, tích phân bằng $\int_\sigma dt = \int_0^{2\pi} dt = 2\pi$.
3. Nếu $df = \omega$ thì quy tắc 2 cho $\int_c \omega = f(c(2\pi)) - f(c(0)) = 0$, mâu thuẫn với mục 2.
4. Bản đồ góc của $S^1$ là một phép tham số hóa $t \mapsto c(t)$, và $c^*\omega = dt$ theo chứng minh của mục 2. Vậy $(\iota^*\omega)(\partial_t) = 1$ tại mỗi điểm, và $\iota^*\omega$ không có không điểm. Cho $f$ là một hàm trơn trên $S^1$. Vì $S^1$ compact, $f$ đạt cực đại tại một điểm $p$ nào đó. Trong bản đồ góc, $f \circ c$ đạt cực đại tại góc của $p$, nên đạo hàm của nó bằng $0$ ở đó, và $df_p = 0$. Vậy $df \ne \iota^*\omega$.
:::

Chứng minh của mục 4 cho thấy nhiều hơn: trên một đa tạp compact, vi phân của mỗi hàm đều có một không điểm. Trường đối vectơ $\iota^*\omega$ là trường $d\theta$ của góc trên đường tròn. Mọi trường đối vectơ trên $S^1$ là một bội hằng của $\iota^*\omega$ cộng với một vi phân, theo @exr:tlie-angle-closed. Chương 10 biến điều này thành nhóm đối đồng điều de Rham thứ nhất, $H^1(S^1) \cong \mathbb{R}$.

::: check chk:tlie-covectors
1. Tìm các thành phần của $F^*(x \, dy)$ với ánh xạ $F(s, t) = (s + t, st)$ từ $\mathbb{R}^2$ vào $\mathbb{R}^2$.
2. Tính $\int_c x \, dy$ với đường tròn đơn vị $c(t) = (\cos t, \sin t)$, $t \in [0, 2\pi]$. $x \, dy$ có phải là một vi phân trên $\mathbb{R}^2 \setminus \{0\}$ không?
3. $\omega = 2xy \, dx + x^2 \, dy$ có phải là vi phân của một hàm trên $\mathbb{R}^2$ không? Nếu có, hãy tìm hàm đó.
:::
