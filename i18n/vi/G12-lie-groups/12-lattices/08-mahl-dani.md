---
title: "Quỹ đạo và việc xấp xỉ bằng phân số"
source: content/G12-lie-groups/12-lattices/08-mahl-dani.md
source_hash: "08e965a4"
translator: agent
reviewed_by: ""
---

Một số thực $\alpha$ có thể được xấp xỉ bằng các phân số $p/q$ tốt đến mức nào? Một thước đo tốt là $q\,|q\alpha - p| = q^2\,|\alpha - p/q|$. Cho $\lVert x \rVert$ là khoảng cách từ số thực $x$ đến số nguyên gần nhất, và cho
$$ c(\alpha) = \inf_{q \ge 1} q\,\lVert q\alpha \rVert . $$ {#eq:mahl-bad}
Số $\alpha$ được gọi là *xấp xỉ kém* nếu $c(\alpha) > 0$. Một số hữu tỉ có $c(\alpha) = 0$, vì $\lVert q\alpha \rVert = 0$ với mẫu số $q$ của nó. Mục này biến câu hỏi thành một câu hỏi về một quỹ đạo trong $X_2$. Cho
$$ \Lambda_\alpha = \begin{pmatrix} 1 & \alpha \\ 0 & 1 \end{pmatrix}\mathbb{Z}^2 = \{ (q\alpha - p, \, q) : p, q \in \mathbb{Z} \} , \qquad g_t = \begin{pmatrix} e^t & 0 \\ 0 & e^{-t} \end{pmatrix} . $$ {#eq:mahl-alpha-lattice}
Khi $t$ tăng, ma trận $g_t$ làm cho tọa độ thứ nhất, là sai số của phân số, dài ra. Nó làm cho tọa độ thứ hai, là mẫu số, ngắn lại. Một phân số tốt $p/q$ là một vectơ ngắn tại một thời điểm nào đó.

::: proposition prop:mahl-dirichlet (Định lý Dirichlet)
Với mọi số vô tỉ $\alpha$, có vô hạn $q \ge 1$ với $q\,\lVert q\alpha \rVert \le 1/\sqrt3$.
:::

::: proof
Cho $t > 1$. Theo @cor:mahl-hermite, dàn $g_t\Lambda_\alpha$ có một vectơ khác không $(e^tx, e^{-t}q)$ với $x = q\alpha - p$ và $e^{2t}x^2 + e^{-2t}q^2 \le 2/\sqrt3$. Nếu $q = 0$ thì $|x| \ge 1$, và điều này sai vì $e^2 > 2/\sqrt3$. Vậy ta có thể lấy $q \ge 1$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $2q|x| \le 2/\sqrt3$. Hơn nữa, $0 < |x| < 2e^{-t}$. Nếu $t$ lớn thì $|x|$ nhỏ hơn tất cả các số $\lVert q'\alpha \rVert$ ứng với một tập hữu hạn bất kỳ các $q'$. Vậy ta tìm được các số $q$ mới hết lần này đến lần khác.
:::

::: lean prop:mahl-dirichlet
:::

::: theorem thm:mahl-dani (Các quỹ đạo bị chặn) {lean="none: not in Mathlib"}
Cho $\alpha$ là một số thực.

1. $\inf_{t \ge 0} \ell(g_t\Lambda_\alpha) = \sqrt{2c(\alpha)}$.
2. Quỹ đạo $\{ g_t\Lambda_\alpha : t \ge 0 \}$ có bao đóng compact trong $X_2$ khi và chỉ khi $\alpha$ xấp xỉ kém.
3. Nếu $\alpha$ hữu tỉ thì $\ell(g_t\Lambda_\alpha) \to 0$ khi $t \to \infty$. Nếu $\alpha$ vô tỉ thì $\ell(g_t\Lambda_\alpha) \ge 1$ với những $t$ lớn tùy ý.
:::

::: proof
1\. Cho $v = (x, q) \in \Lambda_\alpha$ là một vectơ khác không, và cho $q \ge 0$. Với $q = 0$, ta có $|g_tv| \ge e^t \ge 1$. Với $q \ge 1$, ta có $|x| \ge \lVert q\alpha \rVert$ và
$$ |g_tv|^2 = e^{2t}x^2 + e^{-2t}q^2 \ge 2q|x| \ge 2c(\alpha) . $$ {#eq:mahl-am-gm}
Hơn nữa $2c(\alpha) \le 2\lVert \alpha \rVert \le 1$. Vậy $\ell(g_t\Lambda_\alpha)^2 \ge 2c(\alpha)$ với $t \ge 0$.

Đảo lại, cho $q \ge 1$, và chọn $p$ với $|x| = \lVert q\alpha \rVert$. Nếu $x = 0$ thì $|g_tv| = e^{-t}q \to 0$ và $c(\alpha) = 0$. Nếu $x \ne 0$ thì $|x| \le \frac12 < q$, nên có $t > 0$ với $e^{2t} = q/|x|$. Với $t$ này, bất đẳng thức thứ nhất của @eq:mahl-am-gm là một đẳng thức, và $|g_tv|^2 = 2q\,\lVert q\alpha \rVert$. Cận dưới đúng theo $q$ cho phần 1.

2\. Theo @thm:mahl-mahler, bao đóng compact khi và chỉ khi cận dưới đúng trong phần 1 là dương.

3\. Câu thứ nhất là trường hợp $x = 0$ của phần 1. Cho $\alpha$ vô tỉ. Không vectơ khác không nào của $\Lambda_\alpha$ có $x = 0$, nên $|g_tv| \to \infty$ với mỗi vectơ trong số chúng. Do đó vectơ ngắn nhất phải đổi hết lần này đến lần khác. Tại một thời điểm đổi, hai vectơ độc lập $v, w$ đều ngắn nhất, nên $\ell(g_t\Lambda_\alpha)^2 = |g_tv||g_tw| \ge |\det(v, w)| \ge 1$.
:::

Phần 2 là của Dani [@dani1985], người xét các ma trận thay cho số $\alpha$. Nói bằng lời, việc xấp xỉ $\alpha$ là một chuyến đi của quỹ đạo vào điểm nhọn, và một phân số có $q\,\lVert q\alpha \rVert$ nhỏ là một chuyến đi như vậy.

::: example ex:mahl-golden (Số vàng)
Cho $\varphi = \frac{1 + \sqrt5}{2}$, và cho $p$ là số nguyên gần $q\varphi$ nhất, với $x = q\varphi - p$. Số nguyên $p^2 - pq - q^2 = (p - q\varphi)(p + q/\varphi)$ khác $0$. Vì $\varphi + 1/\varphi = \sqrt5$, thừa số thứ hai là $q\sqrt5 - x$. Vậy
$$ q|x| \ge \frac{q}{q\sqrt5 + |x|} \ge \frac{1}{\sqrt5 + 1/(2q)} . $$ {#eq:mahl-golden}
Với $q \ge 2$, số này ít nhất là $0.402$. Với $q = 1$, ta có $\lVert \varphi \rVert = 2 - \varphi = \varphi^{-2} \approx 0.382$, và số này nhỏ hơn. Do đó $c(\varphi) = \varphi^{-2}$, và vectơ ngắn nhất trên cả quỹ đạo có độ dài $\sqrt2/\varphi \approx 0.8740$. Quỹ đạo đạt độ dài này tại $t = \log\varphi \approx 0.481$, với phân số $2/1$.
:::

::: example ex:mahl-pi (Số $\pi$ và một số hữu tỉ)
Với $\alpha = \pi$, phân số $\frac{22}{7}$ cho $2 \cdot 7 \cdot |7\pi - 22| \approx 0.1239$, nên quỹ đạo có một vectơ có độ dài $0.3520$ tại thời điểm $t = 3.34$. Phân số $\frac{355}{113}$ cho một vectơ có độ dài $0.0825$ tại thời điểm $t = 7.57$. Đây là hai chuyến đi vào điểm nhọn (@fig:mahl-dani). Theo @eq:mahl-short, xác suất để một dàn ngẫu nhiên có một vectơ ngắn như vậy chỉ là $0.0065$.

Với $\alpha = \frac27$, vectơ có $q = 7$ và $x = 0$ có độ dài $7e^{-t}$. Quỹ đạo đi vào điểm nhọn và không quay lại.
:::

::: figure fig:mahl-dani {fig=g12-mahl-dani width=0.95}
Độ dài của một vectơ ngắn nhất của $g_t\Lambda_\alpha$ với ba số $\alpha$. Với số vàng, nó nằm trên $0.874$ (nét đứt). Với $\pi$, các phân số $22/7$ và $355/113$ cho hai cực tiểu thấp. Với $2/7$, độ dài dần tới $0$.
:::

Bức hình không quyết định được $\pi$ có xấp xỉ kém hay không, vì nó chỉ cho thấy một phần hữu hạn của quỹ đạo. Một số vô tỉ bậc hai như $\sqrt2$ là xấp xỉ kém, và lý do là một quỹ đạo compact (@exr:mahl-quadratic).

::: check chk:mahl-dani
1. Tính $\ell(\Lambda_{1/2})$, và tìm giới hạn của $e^t\,\ell(g_t\Lambda_{1/2})$ khi $t \to \infty$.
2. Chứng minh rằng $\alpha$ xấp xỉ kém khi và chỉ khi $\alpha + 1$ xấp xỉ kém, và khi đó $c(\alpha + 1) = c(\alpha)$.
3. Tại sao quỹ đạo khi $t \to -\infty$ không cho thông tin nào về $\alpha$?
:::
