---
title: "Nguyên lý Ekeland"
source: content/C17-convex-analysis/03-subdifferentials/05-cvsd-ekeland.md
source_hash: "2f7be787"
translator: agent
reviewed_by: ""
---

Hàm $e^{-t}$ trên $\mathbb{R}$ bị chặn dưới bởi $0$ và không có giá trị nhỏ nhất. Tuy vậy, tại mỗi $t$ với $e^{-t} \le \varepsilon$, độ dốc có giá trị tuyệt đối không vượt quá $\varepsilon$, nên $t$ là điểm cực tiểu của $e^{-w} + \varepsilon \lvert w - t \rvert$. Nguyên lý Ekeland tìm ra các điểm như vậy cho mỗi hàm chính thường, nửa liên tục dưới và bị chặn dưới trên một không gian mêtric đầy đủ. Với nguyên lý này, gần mỗi $\varepsilon$-dưới gradient ta tìm được một dưới gradient chính xác tại một điểm gần đó.

## Nguyên lý

::: theorem thm:cvsd-ekeland (Nguyên lý biến phân Ekeland) {lean="none: Mathlib không có dạng nào của nguyên lý Ekeland cho phát biểu này"}
Cho $(E, d)$ là một không gian mêtric đầy đủ, và cho $f \colon E \to (-\infty, +\infty]$ chính thường, nửa liên tục dưới và bị chặn dưới. Cho $\varepsilon > 0$, $\lambda > 0$, và cho $x_0 \in E$ với $f(x_0) \le \inf f + \varepsilon$. Khi đó tồn tại $z \in E$ sao cho

1. $f(z) + \frac{\varepsilon}{\lambda} d(z, x_0) \le f(x_0)$, nên $f(z) \le f(x_0)$;
2. $d(z, x_0) \le \lambda$;
3. $f(w) > f(z) - \frac{\varepsilon}{\lambda} d(w, z)$ với mọi $w \ne z$.
:::

Phần 3 nói rằng hình nón $w \mapsto f(z) - \frac{\varepsilon}{\lambda} d(w, z)$ nằm dưới đồ thị của $f$ và chỉ gặp đồ thị tại đỉnh của nó. @fig:cvsd-ekeland cho thấy một hình nón như vậy. Định lý này là **nguyên lý biến phân Ekeland** [@ekeland1974].

::: proof
Đặt $\alpha = \varepsilon / \lambda$ và, với $x \in \operatorname{dom} f$,
$$ S(x) = \{ w \in E : f(w) + \alpha \, d(w, x) \le f(x) \} . $$
Hàm $w \mapsto f(w) + \alpha d(w, x)$ nửa liên tục dưới, nên $S(x)$ đóng, và $x \in S(x)$. Nếu $w \in S(x)$ và $u \in S(w)$, thì bất đẳng thức tam giác cho
$$ f(u) + \alpha d(u, x) \le f(u) + \alpha d(u, w) + \alpha d(w, x) \le f(w) + \alpha d(w, x) \le f(x) , $$
nên $S(w) \subseteq S(x)$. Ngoài ra $S(x) \subseteq \operatorname{dom} f$.

Chọn $x_{n+1} \in S(x_n)$ với $f(x_{n+1}) \le \inf_{S(x_n)} f + 2^{-n}$. Infimum này hữu hạn, vì $f$ bị chặn dưới. Các tập $S(x_n)$ giảm dần. Với $w \in S(x_{n+1}) \subseteq S(x_n)$, ta có $f(w) \ge \inf_{S(x_n)} f$, nên
$$ \alpha \, d(w, x_{n+1}) \le f(x_{n+1}) - f(w) \le 2^{-n} . $$
Vậy $S(x_{n+1})$ có đường kính không vượt quá $2^{1-n}/\alpha$. Với $m > n$, điểm $x_m$ thuộc $S(x_{n+1})$, nên $(x_n)$ là một dãy Cauchy. Giới hạn $z$ của nó thuộc mỗi tập đóng $S(x_n)$, và do cận trên của các đường kính, $\bigcap_n S(x_n) = \{ z \}$.

Vì $z \in S(x_0)$, phần 1 đúng. Khi đó $\alpha d(z, x_0) \le f(x_0) - f(z) \le f(x_0) - \inf f \le \varepsilon$, tức là phần 2. Với phần 3, giả sử $w \ne z$ có $f(w) + \alpha d(w, z) \le f(z)$. Khi đó $w \in S(z) \subseteq S(x_n)$ với mỗi $n$, nên $w = z$, một mâu thuẫn.
:::

::: figure fig:cvsd-ekeland {fig=c17-cvsd-ekeland width=0.8}
Một hàm nửa liên tục dưới $f$ trên một khoảng, điểm xuất phát $x_0$, và điểm $z$ của @thm:cvsd-ekeland. Hình nón $w \mapsto f(z) - \alpha \lvert w - z \rvert$ (nét đứt) nằm dưới đồ thị và chỉ gặp nó tại $(z, f(z))$. Đoạn dày trên trục là tập $S(x_0)$ của chứng minh.
:::

Với $f(t) = e^{-t}$, $\lambda = 1$ và $\varepsilon = 0.1$, phần 3 nói rằng $z$ là điểm cực tiểu của $e^{-w} + 0.1 \lvert w - z \rvert$, nên các đạo hàm một phía cho $e^{-z} \le 0.1$, tức là $z \ge \ln 10 = 2.3026$. Mỗi $x_0 \ge \ln 10$ là một điểm xuất phát hợp lệ, và ta có thể lấy $z = x_0$. Thật vậy, với $w \ne z$, tính lồi ngặt và $e^{-z} \le 0.1$ cho $e^{-w} > e^{-z} - e^{-z}(w - z) \ge e^{-z} - 0.1 \lvert w - z \rvert$.

Nguyên lý cần tính nửa liên tục dưới. Trên $E = [0, 1]$, cho $f(t) = t$ với $t > 0$ và $f(0) = 1$. Khi đó $\inf f = 0$, và với $\varepsilon \le \lambda$ không điểm nào thỏa mãn phần 3, vì khi đó $\alpha = \varepsilon / \lambda \le 1$. Với $z > 0$, điểm $w = z/2$ cho $f(w) = z / 2 \le z - \alpha z / 2$. Với $z = 0$, điểm $w = \frac12$ cho $\frac12 \le 1 - \frac{\alpha}{2}$. Tính đầy đủ cũng cần thiết: @exr:cvsd-ekeland-complete cho thấy nguyên lý này đặc trưng cho các không gian mêtric đầy đủ.

## Định lý Brøndsted-Rockafellar

::: theorem thm:cvsd-brondsted-rockafellar (Brøndsted-Rockafellar) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian Banach"}
Cho $X$ là một không gian Banach, cho $f \in \Gamma_0(X)$, cho $\varepsilon \ge 0$, cho $x_0 \in \operatorname{dom} f$, và cho $y_0 \in \partial_\varepsilon f(x_0)$. Khi đó tồn tại $z \in \operatorname{dom} f$ và $y \in \partial f(z)$ với
$$ \lVert z - x_0 \rVert \le \sqrt{\varepsilon} , \qquad \lVert y - y_0 \rVert \le \sqrt{\varepsilon} . $$
:::

::: proof
Với $\varepsilon = 0$, lấy $z = x_0$ và $y = y_0$. Cho $\varepsilon > 0$, và đặt $g(u) = f(u) - \langle u, y_0 \rangle$. Khi đó $g$ chính thường, lồi và nửa liên tục dưới đối với chuẩn. Định nghĩa của $y_0$ cho $g(u) \ge g(x_0) - \varepsilon$ với mọi $u$, nên $g$ bị chặn dưới và $g(x_0) \le \inf g + \varepsilon$.

Áp dụng @thm:cvsd-ekeland cho $g$ trên không gian mêtric đầy đủ $X$, với $\lambda = \sqrt{\varepsilon}$. Khi đó $\varepsilon / \lambda = \sqrt{\varepsilon}$, và ta được $z$ với $\lVert z - x_0 \rVert \le \sqrt{\varepsilon}$, $g(z) \le g(x_0)$, và
$$ g(w) \ge g(z) - \sqrt{\varepsilon} \, \lVert w - z \rVert \qquad \text{với mọi } w \in X . $$
Vậy $z \in \operatorname{dom} f$, và $z$ là điểm cực tiểu của $g + h$ với $h(w) = \sqrt{\varepsilon} \lVert w - z \rVert$. Do đó $0 \in \partial (g + h)(z)$. Hàm $h$ lồi và liên tục trên $X$, nên @thm:cvsd-sum-rule cho $\partial (g + h)(z) = \partial h(z) + \partial g(z)$. Theo @ex:cvsd-norm, $\partial h(z) = \sqrt{\varepsilon} \, \overline{B}_{X^*}$. Vậy $0 = v + (y - y_0)$ với $\lVert v \rVert \le \sqrt{\varepsilon}$ và $y - y_0 \in \partial g(z)$, tức là $y \in \partial f(z)$. Và $\lVert y - y_0 \rVert = \lVert v \rVert \le \sqrt{\varepsilon}$.
:::

Cùng chứng minh đó với một $\lambda > 0$ tùy ý cho $\lVert z - x_0 \rVert \le \lambda$ và $\lVert y - y_0 \rVert \le \varepsilon / \lambda$. Trong @sec:cvsd-opening, các điểm $z^{(N)}$ cho định lý này bằng tính toán trực tiếp, với $y = y_0 = y^{(N)}$.

::: corollary cor:cvsd-dense-domain (Các điểm có dưới gradient) {lean="none: Mathlib không có dưới vi phân của một hàm nhận giá trị thực mở rộng trên một không gian Banach"}
Cho $X$ là một không gian Banach và cho $f \in \Gamma_0(X)$. Khi đó $\operatorname{dom} \partial f$ trù mật trong $\operatorname{dom} f$.
:::

::: proof
Cho $x \in \operatorname{dom} f$ và $\delta > 0$. Theo @sec:cvsd-epsilon, tập $\partial_{\delta^2} f(x)$ không rỗng. @thm:cvsd-brondsted-rockafellar cho $z \in \operatorname{dom} \partial f$ với $\lVert z - x \rVert \le \delta$.
:::

## Một chứng minh thứ hai của định lý Bishop-Phelps

Cho $C$ là một tập con lồi đóng không rỗng của một không gian Banach $X$. Khi đó $\iota_C \in \Gamma_0(X)$, và $\partial \iota_C(z) = N_C(z)$ là tập các phiếm hàm đạt $\sup_C$ tại $z$. Ta chứng minh lại @thm:csep-bishop-phelps.

Phần 2. Cho $C$ bị chặn, cho $\varphi \in X^*$ và $\delta > 0$. Khi đó $\sup_C \varphi$ hữu hạn. Chọn $x \in C$ với $\langle x, \varphi \rangle \ge \sup_C \varphi - \delta^2$. Khi đó $\varphi \in \partial_{\delta^2} \iota_C(x)$. @thm:cvsd-brondsted-rockafellar cho $z \in C$ và $\psi \in N_C(z)$ với $\lVert \psi - \varphi \rVert \le \delta$, và $\psi$ đạt $\sup_C \psi$ tại $z$.

Phần 1. Cho $x$ là một điểm biên của $C$, và cho $0 < \delta < 1$. Chọn $p \notin C$ với $\eta = \lVert p - x \rVert < \delta^2$. Áp dụng phần 2 của @thm:csep-separation cho tập compact $\{ p \}$ và $C$, rồi đổi dấu, ta được $\varphi \ne 0$ với $\sup_C \varphi < \langle p, \varphi \rangle$. Ta co giãn nó để có $\lVert \varphi \rVert = 1$. Với $u \in C$,
$$ \langle u - x, \varphi \rangle = \langle u - p, \varphi \rangle + \langle p - x, \varphi \rangle < \eta , $$
nên $\varphi \in \partial_\eta \iota_C(x)$. @thm:cvsd-brondsted-rockafellar cho $z \in C$ và $\psi \in N_C(z)$ với $\lVert z - x \rVert \le \sqrt{\eta} < \delta$ và $\lVert \psi - \varphi \rVert \le \sqrt{\eta} < 1$. Vậy $\psi \ne 0$, và $z$ là một điểm tựa của $C$ cách $x$ một khoảng nhỏ hơn $\delta$.

::: check chk:cvsd-ekeland
1. Cho $f(t) = t^2$ trên $\mathbb{R}$, $x_0 = 1$, $\varepsilon = 1$ và $\lambda = 1$. Chứng tỏ rằng $z = \frac12$ thỏa mãn ba phần của @thm:cvsd-ekeland.
2. Cho $f(t) = \lvert t \rvert$ và $x_0 = 1$. Tìm $\varepsilon$ nhỏ nhất với $y_0 = 0 \in \partial_\varepsilon f(1)$, và tìm $z$ và $y$ như trong @thm:cvsd-brondsted-rockafellar.
3. Chứng minh của @thm:cvsd-brondsted-rockafellar dùng tính đầy đủ của $X$ ở chỗ nào?
:::
