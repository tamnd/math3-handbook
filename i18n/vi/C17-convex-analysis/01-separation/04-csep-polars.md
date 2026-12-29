---
title: "Tập cực và định lý song cực"
source: content/C17-convex-analysis/01-separation/04-csep-polars.md
source_hash: "5da2e3d3"
translator: agent
reviewed_by: ""
---

Nón đối ngẫu của C4 (@def:cvxs-dual-cone) và tập cực của N7 (@def:wtop-polar) là hai trường hợp của cùng một phép dựng. Trong mục này $(X, Y)$ là một cặp đối ngẫu (@def:csep-dual-pair), và các bao đóng trong $X$ và $Y$ được lấy theo $\sigma(X, Y)$ và $\sigma(Y, X)$.

## Tập cực

Lấy nửa đường thẳng $A = \{ (t, 0) : t \ge 0 \}$ trong $\mathbb{R}^2$. Các vectơ $y$ với $\langle a, y \rangle \le 1$ với mỗi $a \in A$ là các vectơ có $t y_1 \le 1$ với mỗi $t \ge 0$, nên chúng lập thành nửa mặt phẳng $y_1 \le 0$. Các vectơ $x$ với $\langle x, y \rangle \le 1$ trên nửa mặt phẳng này thỏa mãn $x_2 = 0$ và $x_1 \ge 0$, và chúng lại lập thành $A$.

Một nón trong một không gian vectơ là một tập khác rỗng $K$ với $t K \subseteq K$ với mỗi $t \ge 0$. Vậy $0 \in K$.

::: definition def:csep-polar (Tập cực một phía, nón cực) {lean="none: Mathlib có tập cực tuyệt đối dưới tên LinearMap.polar, còn tập cực một phía được để lại cho một lượt làm sau"}
Cho $(X, Y)$ là một cặp đối ngẫu, và cho $A \subseteq X$. Tập cực một phía của $A$ là
$$ A^\circ = \{ y \in Y : \langle a, y \rangle \le 1 \text{ với mỗi } a \in A \} . $$
Với một nón $K \subseteq X$, **nón cực** $K^-$ và nón đối ngẫu $K^*$ là
$$ K^- = \{ y \in Y : \langle k, y \rangle \le 0 \text{ với mỗi } k \in K \} , \qquad K^* = -K^- . $$
Tập cực của các tập con của $Y$ là các tập con của $X$, được định nghĩa theo cùng cách đó, và $A^{\circ\circ} = (A^\circ)^\circ$.
:::

Với $X = Y = \mathbb{R}^n$, nón $K^*$ là nón đối ngẫu của @def:cvxs-dual-cone. Tập cực của N7 là tập cực tuyệt đối $\{ f \in X^* : \lvert f(x) \rvert \le 1 \text{ với } x \in A \}$. Nó là tập cực một phía của $A \cup (-A)$, và hai tập cực trùng nhau khi $A = -A$. Trong chương này $A^\circ$ nghĩa là tập cực một phía.

Với một nón $K$, tập cực một phía là nón cực, $K^\circ = K^-$ (@exr:csep-polar-of-cone). Mỗi tập cực là lồi, chứa $0$, và đóng, vì là một giao của các nửa không gian đóng. Phép lấy tập cực đảo chiều các bao hàm thức, và $A \subseteq A^{\circ\circ}$.

## Định lý song cực

**Định lý song cực** cho biết $A^{\circ\circ}$ là tập nào.

::: theorem thm:csep-bipolar (Định lý song cực) {lean="none: định lý song cực một phía được để lại cho một lượt làm sau"}
Cho $(X, Y)$ là một cặp đối ngẫu, và cho $A \subseteq X$. Khi đó $A^{\circ\circ}$ là bao đóng của $\operatorname{conv}(A \cup \{ 0 \})$ theo $\sigma(X, Y)$.
:::

::: proof
Cho $D$ là bao đóng này. Tập $A^{\circ\circ}$ chứa $A$ và $0$, và nó lồi và đóng theo $\sigma(X, Y)$. Vậy $D \subseteq A^{\circ\circ}$.

Ngược lại, lấy $x_0 \notin D$. Áp dụng phần 2 của @thm:csep-separation trong $X$ với $\sigma(X, Y)$ cho tập compact $\{ x_0 \}$ và tập lồi đóng $D$. Nó cho một phiếm hàm tuyến tính liên tục có giá trị tại $x_0$ lớn hơn supremum của nó trên $D$. Theo @thm:csep-dual-pair, phiếm hàm đó là $\langle \cdot , y \rangle$ với một $y \in Y$ nào đó. Vậy $\beta = \sup_D \langle \cdot , y \rangle < \langle x_0, y \rangle$, và $\beta \ge 0$ vì $0 \in D$. Chọn $\gamma$ với $\beta < \gamma < \langle x_0, y \rangle$. Khi đó $\gamma > 0$, và $\langle a, y / \gamma \rangle \le \beta / \gamma < 1$ với mỗi $a \in A$. Vậy $y / \gamma \in A^\circ$. Nhưng $\langle x_0, y / \gamma \rangle > 1$, nên $x_0 \notin A^{\circ\circ}$.
:::

Với một nón $K$, tập $\operatorname{conv} K$ là nón lồi mà $K$ sinh ra. Vậy $K^{--}$ là nón lồi đóng mà $K$ sinh ra, và $K^{--} = K$ với một nón lồi đóng $K$. Vì $(-L)^- = -(L^-)$, ta cũng có $K^{**} = K^{--}$. Điều này mở rộng @prop:cvxs-bidual-cone từ $\mathbb{R}^n$ sang mọi cặp đối ngẫu.

@fig:csep-polar cho thấy một tập $A$ gồm ba điểm của $\mathbb{R}^2$ có bao lồi không chứa $0$. Mỗi điểm $a$ cho một nửa mặt phẳng $\langle a, y \rangle \le 1$, và $A^\circ$ là miền không bị chặn được tạo bởi giao của ba nửa mặt phẳng này.

::: figure fig:csep-polar {fig=c17-csep-polar width=0.95}
Trái: các điểm $p_1 = (\frac32, \frac12)$, $p_2 = (\frac12, \frac32)$ và $p_3 = (-1, \frac12)$ của $A$, gốc tọa độ, và bao lồi của $A$ và $0$, tức là $A^{\circ\circ}$. Phải: tập cực $A^\circ$, bị khung hình cắt bớt. Nó không bị chặn, vì $0$ nằm trên biên của bao. Hai góc của nó là $(\frac12, \frac12)$ và $(-\frac47, \frac67)$.
:::

1. Không gian con. Với một không gian con $M$ của $X$, $M^\circ = M^- = \{ y : \langle m, y \rangle = 0 \text{ với } m \in M \}$, tức là linh hóa tử. Định lý song cực cho $M^{\circ\circ} = \overline{M}$.
2. Hình cầu. Với $1 < p < \infty$, cặp đối ngẫu $(\ell^p, \ell^q)$ và hình cầu đơn vị đóng $A$ của $\ell^p$, tập cực $A^\circ$ là hình cầu đơn vị đóng của $\ell^q$. Thật vậy $\sup_{a \in A} \langle a, y \rangle = \lVert y \rVert_q$ theo bất đẳng thức Hölder và @prop:refl-holder-norm.
3. Một hình tròn có $0$ trên biên. Cho $A = \{ x \in \mathbb{R}^2 : \lVert x - e_1 \rVert \le 1 \}$. Khi đó $\sup_A \langle \cdot , y \rangle = y_1 + \lVert y \rVert$, và $A^\circ$ là tập $y_1 + \lVert y \rVert \le 1$. Bình phương $\lVert y \rVert \le 1 - y_1$ cho $y_1 \le \frac12 (1 - y_2^2)$, miền ở bên trái một parabol. Một lần nữa, $0$ trên biên của $A$ làm cho tập cực không bị chặn.
4. Hàm không âm. Cho $1 \le p < \infty$, $X = L^p[0, 1]$, $Y = L^q[0, 1]$ với $\langle u, v \rangle = \int_0^1 u v \, dt$, và $K = \{ u : u \ge 0 \text{ hầu khắp nơi} \}$. Khi đó $K^- = \{ v : v \le 0 \text{ hầu khắp nơi} \}$. Thật vậy, nếu $v \in K^-$ và $E = \{ v > 0 \}$ có độ đo dương, thì $u = 1_E$ sẽ cho $\langle u, v \rangle > 0$. Vậy $K^*$ là nón các hàm không âm trong $L^q$.

## Hàm tựa

Tập cực của một tập ghi lại một tập mức của một hàm trên $Y$. Toàn bộ hàm đó mang nhiều thông tin hơn.

::: proposition prop:csep-support-function (Hàm tựa) {lean="none: Mathlib không có hàm tựa"}
Cho $(X, Y)$ là một cặp đối ngẫu, và cho $A \subseteq X$ khác rỗng. Hàm tựa của nó là $\sigma_A(y) = \sup_{a \in A} \langle a, y \rangle$, với giá trị trong $(-\infty, \infty]$.

1. $\sigma_A(t y) = t \sigma_A(y)$ với $t > 0$, $\sigma_A(y + y') \le \sigma_A(y) + \sigma_A(y')$, và $\sigma_A = \sigma_{\overline{\operatorname{conv}}\, A}$, trong đó bao đóng được lấy theo $\sigma(X, Y)$.
2. $A^\circ = \{ y : \sigma_A(y) \le 1 \}$.
3. Bao đóng của $\operatorname{conv} A$ là $\{ x : \langle x, y \rangle \le \sigma_A(y) \text{ với mỗi } y \in Y \}$. Nói riêng, hai tập lồi đóng có cùng hàm tựa thì bằng nhau.
:::

::: proof
Phần 1. Một supremum của các hàm tuyến tính là thuần nhất dương và dưới cộng tính. Một tổ hợp lồi của các điểm của $A$ cho giá trị không quá giá trị lớn nhất trong các giá trị của chúng, và giới hạn của một lưới cho giá trị không quá supremum, vì $\langle \cdot , y \rangle$ liên tục. Phần 2 phát biểu lại @def:csep-polar.

Phần 3. Mỗi điểm của bao lồi đóng $D$ thỏa mãn các bất đẳng thức theo phần 1. Nếu $x_0 \notin D$, phần 2 của @thm:csep-separation và @thm:csep-dual-pair cho một $y$ với $\langle x_0, y \rangle > \sup_D \langle \cdot , y \rangle = \sigma_A(y)$.
:::

Với một nón $K$, hàm tựa bằng $0$ trên $K^-$ và bằng $\infty$ ở ngoài $K^-$. Một tập không lồi có cùng hàm tựa với bao lồi đóng của nó, nên phần 3 cần các tập lồi đóng.

## Phép tính với các nón cực

::: proposition prop:csep-cone-calculus (Nón cực của tổng và giao) {lean="none: không dự định nối với Lean"}
Cho $(X, Y)$ là một cặp đối ngẫu, và cho $K_1, K_2 \subseteq X$ là các nón lồi.

1. $(K_1 + K_2)^- = K_1^- \cap K_2^-$.
2. Nếu $K_1$ và $K_2$ đóng theo $\sigma(X, Y)$, thì $(K_1 \cap K_2)^-$ là bao đóng của $K_1^- + K_2^-$ theo $\sigma(Y, X)$.
:::

::: proof
Phần 1. Cho $y \in (K_1 + K_2)^-$. Với $k_1 \in K_1$ ta có $k_1 = k_1 + 0 \in K_1 + K_2$, nên $\langle k_1, y \rangle \le 0$, và cũng vậy với $K_2$. Ngược lại, nếu $y \in K_1^- \cap K_2^-$, thì $\langle k_1 + k_2, y \rangle \le 0$.

Phần 2. Áp dụng phần 1 cho các nón $K_1^-$ và $K_2^-$ của cặp đối ngẫu $(Y, X)$. Cùng với @thm:csep-bipolar, điều này cho $(K_1^- + K_2^-)^- = K_1^{--} \cap K_2^{--} = K_1 \cap K_2$. Lấy nón cực một lần nữa. Tập $K_1^- + K_2^-$ là một nón lồi, nên @thm:csep-bipolar cho $(K_1 \cap K_2)^- = (K_1^- + K_2^-)^{--} = \overline{K_1^- + K_2^-}$.
:::

Bao đóng trong phần 2 là cần thiết. Tổng của hai nón lồi đóng không nhất thiết đóng, ngay cả trong $\mathbb{R}^3$ (@exr:csep-cones-sum).

::: check chk:csep-polars
1. Tìm tập cực của hình vuông $[-1, 1]^2$ trong $\mathbb{R}^2$.
2. Tìm $K^-$ với $K = \{ x \in \mathbb{R}^2 : x_2 \ge \lvert x_1 \rvert \}$.
3. Cho $A = \{ e_1 \}$ trong $\mathbb{R}^2$. Tìm $A^\circ$ và $A^{\circ\circ}$.
:::
